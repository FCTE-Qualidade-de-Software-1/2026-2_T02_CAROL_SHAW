#!/usr/bin/env python3
"""
Gera as métricas de gestão do projeto (PSM-CID) diretamente a partir das
Issues do GitHub e salva os resultados dentro do repositório.

Substitui o antigo pipeline Grafana + PostgreSQL (camadas bronze/silver/gold).
Cada painel do dashboard "PSM" do Grafana foi reproduzido com a mesma regra
de cálculo das views SQL originais:

    Painel Grafana              View/consulta original               Saída gerada
    -------------------------   ----------------------------------   ------------------------------
    1  Burndown                 gold.vw_burndown                     <milestone>/burndown.png
    5  Horas por Membros        gold.vw_membro_horas                 <milestone>/horas_membro.png
    6  Estimado vs Real         gold.vw_milestone_estimativa_vs_real <milestone>/estimado_vs_real.png
    8  Desempenho por Issue     silver.issues + gold.vw_lead_time    <milestone>/desempenho_issue.md
    10 Desempenho Milestone     silver.issues + gold.vw_lead_time    <milestone>/resumo.md
    11 Esforço por Issue        silver.issues                        <milestone>/esforco_issue.md
    12 Taxa de Conclusão        silver.issues                        <milestone>/taxa_conclusao.md

Os dados brutos usados (equivalentes à camada "silver") ficam em
docs/gestao/metricas/dados/issues.json, para que os números possam ser
auditados mesmo sem acesso à API.

Uso:
    GITHUB_TOKEN=<token com leitura de issues> python scripts/gestao/gerar_metricas_gestao.py

No GitHub Actions o token é o próprio secrets.GITHUB_TOKEN (ver
.github/workflows/metricas-gestao.yml). Nunca escreva tokens neste arquivo.
"""

from __future__ import annotations

import json
import os
import re
import sys
import unicodedata
from collections import defaultdict
from datetime import date, datetime, timedelta, timezone
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

import requests

import matplotlib

matplotlib.use("Agg")
import matplotlib.dates as mdates  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402

REPO = os.getenv("GITHUB_REPOSITORY", "FCTE-Qualidade-de-Software-1/2026-2_T02_CAROL_SHAW")
REPO_URL = f"https://github.com/{REPO}"
RAIZ = Path(__file__).resolve().parents[2]
SAIDA = Path(os.getenv("METRICAS_SAIDA", RAIZ / "docs" / "gestao" / "metricas"))
CUSTO_HORA = Decimal("50")  # R$ 50,00/h — parâmetro didático (ver recursos.md)

# Paleta "classic" do Grafana, para manter a identidade visual dos painéis.
GRAFANA_CLASSIC = ["#73BF69", "#F2CC0C", "#8AB8FF", "#FF780D", "#F2495C",
                   "#5794F2", "#B877D9", "#705DA0", "#37872D", "#FADE2A"]
COR_ESTIMADO = "#CC9D00"   # dark-yellow
COR_REALIZADO = "#37872D"  # semi-dark-green

GRAPHQL_QUERY = """
query ($owner: String!, $name: String!, $cursor: String) {
  repository(owner: $owner, name: $name) {
    issues(first: 100, after: $cursor, orderBy: {field: CREATED_AT, direction: ASC}) {
      pageInfo { hasNextPage endCursor }
      nodes {
        number
        title
        state
        createdAt
        closedAt
        updatedAt
        body
        assignees(first: 20) { nodes { login } }
        labels(first: 20) { nodes { name } }
        milestone { title dueOn }
      }
    }
  }
}
"""

RE_HE = re.compile(r"Horas Estimadas:\s*([0-9.,]+)", re.IGNORECASE)
RE_HR = re.compile(r"Horas Reais:\s*([0-9.,]+)", re.IGNORECASE)


# --------------------------------------------------------------------------- #
# Extração (equivalente às camadas bronze -> silver)
# --------------------------------------------------------------------------- #
def buscar_issues(token: str) -> list[dict]:
    owner, name = REPO.split("/")
    headers = {"Authorization": f"Bearer {token}"}
    issues, cursor = [], None
    while True:
        resp = requests.post(
            "https://api.github.com/graphql",
            json={"query": GRAPHQL_QUERY,
                  "variables": {"owner": owner, "name": name, "cursor": cursor}},
            headers=headers, timeout=60,
        )
        resp.raise_for_status()
        payload = resp.json()
        if "errors" in payload:
            raise RuntimeError(payload["errors"])
        bloco = payload["data"]["repository"]["issues"]
        issues.extend(bloco["nodes"])
        if not bloco["pageInfo"]["hasNextPage"]:
            return issues
        cursor = bloco["pageInfo"]["endCursor"]


def extrair_horas(regex: re.Pattern, corpo: str | None) -> Decimal:
    """Mesma regra do ETL: primeiro número após o rótulo; ausente = 0."""
    m = regex.search(corpo or "")
    if not m:
        return Decimal(0)
    valor = m.group(1).replace(",", ".").strip(".")
    try:
        return Decimal(valor)
    except Exception:
        return Decimal(0)


def parse_ts(valor: str | None) -> datetime | None:
    if not valor:
        return None
    return datetime.fromisoformat(valor.replace("Z", "+00:00"))


def para_silver(bruto: dict) -> dict:
    assignees = [a["login"] for a in bruto["assignees"]["nodes"]]
    milestone = bruto.get("milestone") or {}
    return {
        "numero": bruto["number"],
        "titulo": bruto["title"],
        "estado": bruto["state"],
        "criada_em": bruto["createdAt"],
        "fechada_em": bruto["closedAt"],
        "atualizada_em": bruto["updatedAt"],
        "responsaveis": assignees,
        "labels": [lbl["name"] for lbl in bruto["labels"]["nodes"]],
        "milestone": milestone.get("title") or "Sem Milestone",
        "milestone_prazo": milestone.get("dueOn"),
        "horas_estimadas": str(extrair_horas(RE_HE, bruto.get("body"))),
        "horas_reais": str(extrair_horas(RE_HR, bruto.get("body"))),
    }


# --------------------------------------------------------------------------- #
# Formatação
# --------------------------------------------------------------------------- #
def arred(valor: Decimal, casas: int = 0) -> Decimal:
    """ROUND do PostgreSQL (meio para longe do zero)."""
    return valor.quantize(Decimal(1).scaleb(-casas), rounding=ROUND_HALF_UP)


def num(valor: Decimal, casas: int | None = None) -> str:
    if casas is not None:
        valor = arred(valor, casas)
    texto = format(valor.normalize(), "f") if casas is None else format(valor, "f")
    return texto.replace(".", ",")


def horas(valor: Decimal) -> str:
    return f"{num(valor)}h"


def reais(valor: Decimal) -> str:
    inteiro, _, cent = f"{arred(valor, 2):f}".partition(".")
    inteiro = f"{int(inteiro):,}".replace(",", ".")
    return f"R$ {inteiro},{cent or '00'}"


def slug(texto: str) -> str:
    texto = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", texto.lower()).strip("-")


def link_issue(n: int) -> str:
    return f"[#{n}]({REPO_URL}/issues/{n})"


def tabela_md(cabecalho: list[str], linhas: list[list[str]], alinhamento: list[str]) -> str:
    esc = lambda s: str(s).replace("|", "\\|")  # noqa: E731
    out = ["| " + " | ".join(cabecalho) + " |",
           "| " + " | ".join(alinhamento) + " |"]
    out += ["| " + " | ".join(esc(c) for c in linha) + " |" for linha in linhas]
    return "\n".join(out) + "\n"


# --------------------------------------------------------------------------- #
# Painéis
# --------------------------------------------------------------------------- #
def dec(i: dict, campo: str) -> Decimal:
    return Decimal(i[campo])


def lead_time_horas(i: dict) -> Decimal | None:
    if i["estado"] != "CLOSED" or not i["fechada_em"]:
        return None
    delta = parse_ts(i["fechada_em"]) - parse_ts(i["criada_em"])
    return Decimal(delta.total_seconds()) / Decimal(3600)


def painel_resumo(nome: str, iss: list[dict]) -> str:
    """Painel 10 — Desempenho Milestone."""
    total = len(iss)
    concluidas = sum(1 for i in iss if i["estado"] == "CLOSED")
    inicio = min(parse_ts(i["criada_em"]) for i in iss)
    prazos = [parse_ts(i["milestone_prazo"]) for i in iss if i["milestone_prazo"]]
    leads = [lt for lt in map(lead_time_horas, iss) if lt is not None]
    taxa = num(arred(Decimal(concluidas) / Decimal(total) * 100)) if total else "0"
    medio = num(sum(leads) / len(leads), 1) if leads else "0"
    fim = (max(prazos).strftime("%d/%m/%Y") + " (data de entrega planejada)") if prazos else "Sem prazo definido"
    linhas = [
        ["Nome da Milestone", nome],
        ["Data de Início", inicio.strftime("%d/%m/%Y")],
        ["Data de Fim (Ciclo de Fechamento)", fim],
        ["Total de Issues Cadastradas", str(total)],
        ["Issues Concluídas", str(concluidas)],
        ["Taxa de Conclusão", f"{taxa}%"],
        ["Tempo Médio de Conclusão por Tarefa", f"~{medio} horas"],
    ]
    return tabela_md(["Propriedade / Indicador", "Dado da Milestone"], linhas, [":---", ":---"])


def painel_taxa(nome: str, iss: list[dict]) -> str:
    """Painel 12 — Taxa de Conclusão."""
    total = len(iss)
    concluidas = sum(1 for i in iss if i["estado"] == "CLOSED")
    taxa = num(arred(Decimal(concluidas) / Decimal(total) * 100)) if total else "0"
    return (
        f"$$\\text{{Taxa de Conclusão ({nome})}} = \\left( \\frac{{{concluidas}}}{{{total}}} \\right)"
        f" \\times 100 = {taxa}\\%$$\n"
    )


def painel_esforco(iss: list[dict]) -> str:
    """Painel 11 — Esforço por Issue (ordem: estado ASC, título ASC)."""
    linhas = []
    for i in sorted(iss, key=lambda x: (x["estado"], x["titulo"].casefold())):
        he, hr = dec(i, "horas_estimadas"), dec(i, "horas_reais")
        fechada = i["estado"] == "CLOSED"
        if not fechada:
            var = "-"
        elif he == 0:
            var = "N/A"
        else:
            var = f"{num(arred((hr - he) / he * 100))}%"
        linhas.append([
            f"{link_issue(i['numero'])} {i['titulo']}",
            ", ".join(i["responsaveis"]) or "Não atribuído",
            "Concluída" if fechada else "Em Andamento",
            horas(he),
            horas(hr) if fechada else "-",
            var,
            reais(hr * CUSTO_HORA) if fechada else "-",
        ])
    return tabela_md(
        ["Descrição da Tarefa", "Responsável", "Status", "He (Estimado)",
         "Hr (Realizado)", "Variação (%)", "Custo Equivalente"],
        linhas, [":---", ":---", ":---:", "---:", "---:", "---:", "---:"],
    )


def painel_desempenho(iss: list[dict]) -> str:
    """Painel 8 — Desempenho por Issue (ordem: número ASC)."""
    linhas = []
    for i in sorted(iss, key=lambda x: x["numero"]):
        fechada = i["estado"] == "CLOSED"
        lt = lead_time_horas(i)
        hr = dec(i, "horas_reais")
        if not fechada:
            lead, ciclo = "Em andamento", "Não apurado"
        else:
            lead = f"{num(lt / 24, 1)} dias" if lt is not None else "Não apurado"
            ciclo = horas(hr) if hr > 0 else "Não informado na issue"
        linhas.append([link_issue(i["numero"]), i["titulo"],
                       "Concluída" if fechada else "Aberta", lead, ciclo])
    return tabela_md(["Issue", "Nome", "Status", "Lead Time", "Cycle Time"], linhas,
                     [":---:", ":---", ":---", ":---", ":---"])


def estilo_eixos(ax):
    for lado in ("top", "right"):
        ax.spines[lado].set_visible(False)
    ax.grid(alpha=0.25)
    ax.set_axisbelow(True)


def salvar(fig, caminho: Path):
    fig.tight_layout()
    fig.savefig(caminho, dpi=150, metadata={"Software": None})
    plt.close(fig)


def grafico_burndown(nome: str, iss: list[dict], hoje: date, caminho: Path):
    """Painel 1 — issues em aberto ao fim de cada dia (datas em UTC, como na view)."""
    criadas = [parse_ts(i["criada_em"]).date() for i in iss]
    fechadas = [parse_ts(i["fechada_em"]).date() if i["fechada_em"] else None for i in iss]
    inicio = min(criadas)
    todas_fechadas = all(f is not None for f in fechadas)
    fim = max(fechadas) if todas_fechadas else hoje
    dias, restantes = [], []
    d = inicio
    while d <= fim:
        dias.append(d)
        restantes.append(sum(1 for c, f in zip(criadas, fechadas) if c <= d and (f is None or f > d)))
        d += timedelta(days=1)

    fig, ax = plt.subplots(figsize=(9, 4))
    ax.plot(dias, restantes, color=GRAFANA_CLASSIC[0], marker="o", markersize=4, linewidth=1.5,
            label="issues_restantes")
    ax.fill_between(dias, restantes, color=GRAFANA_CLASSIC[0], alpha=0.21)
    ax.set_title(f"Burndown — {nome}")
    ax.set_ylabel("Issues em aberto")
    ax.set_ylim(bottom=0)
    ax.yaxis.get_major_locator().set_params(integer=True)
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%d/%m"))
    ax.legend(loc="upper right", frameon=False)
    estilo_eixos(ax)
    salvar(fig, caminho)


def grafico_horas_membro(nome: str, iss: list[dict], caminho: Path) -> bool:
    """Painel 5 — horas reais por membro (issues fechadas; cada responsável recebe as horas da issue)."""
    total = defaultdict(Decimal)
    for i in iss:
        if i["estado"] == "CLOSED" and i["responsaveis"]:
            for m in i["responsaveis"]:
                total[m] += dec(i, "horas_reais")
    if not total:
        return False
    itens = sorted(total.items(), key=lambda kv: (-kv[1], kv[0]))
    membros = [m for m, _ in itens]
    valores = [float(v) for _, v in itens]
    cores = [GRAFANA_CLASSIC[k % len(GRAFANA_CLASSIC)] for k in range(len(membros))]

    fig, ax = plt.subplots(figsize=(9, 0.55 * len(membros) + 1.4))
    barras = ax.barh(membros, valores, color=cores, alpha=0.85, height=0.75)
    ax.invert_yaxis()
    ax.bar_label(barras, labels=[horas(v) for _, v in itens], padding=4, fontsize=9)
    ax.set_title(f"Horas por Membro — {nome}")
    ax.set_xlabel("Horas Trabalhadas (Hr)")
    ax.set_xlim(0, max(valores) * 1.15 if max(valores) else 1)
    estilo_eixos(ax)
    salvar(fig, caminho)
    return True


def grafico_estimado_real(nome: str, iss: list[dict], caminho: Path):
    """Painel 6 — soma de He e Hr de todas as issues da milestone."""
    he = sum((dec(i, "horas_estimadas") for i in iss), Decimal(0))
    hr = sum((dec(i, "horas_reais") for i in iss), Decimal(0))
    fig, ax = plt.subplots(figsize=(6, 3.6))
    larg = 0.35
    b1 = ax.bar([-larg / 2], [float(he)], larg, color=COR_ESTIMADO, label="Total Estimado")
    b2 = ax.bar([larg / 2], [float(hr)], larg, color=COR_REALIZADO, label="Total Realizado")
    ax.bar_label(b1, labels=[horas(he)], padding=3, fontsize=9)
    ax.bar_label(b2, labels=[horas(hr)], padding=3, fontsize=9)
    ax.set_xticks([0], [nome])
    ax.set_ylabel("Horas")
    ax.set_ylim(0, float(max(he, hr)) * 1.18 or 1)
    ax.set_title(f"Estimado vs Real — {nome}")
    ax.legend(loc="center left", bbox_to_anchor=(1.0, 0.5), frameon=False)
    estilo_eixos(ax)
    salvar(fig, caminho)


# --------------------------------------------------------------------------- #
def main() -> int:
    token = os.getenv("GITHUB_TOKEN") or os.getenv("GH_TOKEN")
    if not token:
        print("Defina GITHUB_TOKEN (ou GH_TOKEN) com permissão de leitura de issues.", file=sys.stderr)
        return 1

    issues = [para_silver(i) for i in buscar_issues(token)]
    issues.sort(key=lambda i: i["numero"])
    hoje = datetime.now(timezone.utc).date()

    SAIDA.mkdir(parents=True, exist_ok=True)
    (SAIDA / "dados").mkdir(exist_ok=True)
    (SAIDA / "dados" / "issues.json").write_text(
        json.dumps(issues, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    por_milestone: dict[str, list[dict]] = defaultdict(list)
    for i in issues:
        por_milestone[i["milestone"]].append(i)

    indice = []
    for nome, iss in sorted(por_milestone.items(), key=lambda kv: min(i["criada_em"] for i in kv[1])):
        pasta = SAIDA / slug(nome)
        pasta.mkdir(exist_ok=True)
        (pasta / "resumo.md").write_text(painel_resumo(nome, iss), encoding="utf-8")
        (pasta / "taxa_conclusao.md").write_text(painel_taxa(nome, iss), encoding="utf-8")
        (pasta / "esforco_issue.md").write_text(painel_esforco(iss), encoding="utf-8")
        (pasta / "desempenho_issue.md").write_text(painel_desempenho(iss), encoding="utf-8")
        grafico_burndown(nome, iss, hoje, pasta / "burndown.png")
        grafico_estimado_real(nome, iss, pasta / "estimado_vs_real.png")
        tem_membros = grafico_horas_membro(nome, iss, pasta / "horas_membro.png")
        if not tem_membros and (pasta / "horas_membro.png").exists():
            (pasta / "horas_membro.png").unlink()
        indice.append(f"| {nome} | `{slug(nome)}/` | {len(iss)} |")
        print(f"[ok] {nome}: {len(iss)} issues -> {pasta.relative_to(RAIZ)}")

    ultima = max(i["atualizada_em"] for i in issues)
    (SAIDA / "README.md").write_text(
        "# Métricas de gestão geradas automaticamente\n\n"
        "Arquivos gerados por `scripts/gestao/gerar_metricas_gestao.py` a partir das Issues do GitHub "
        "(workflow `.github/workflows/metricas-gestao.yml`). **Não edite à mão**: as alterações serão "
        "sobrescritas na próxima execução.\n\n"
        f"Última atividade registrada nas issues: `{ultima}` (UTC).\n\n"
        "| Milestone | Pasta | Issues |\n| :--- | :--- | ---: |\n" + "\n".join(indice) + "\n",
        encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
