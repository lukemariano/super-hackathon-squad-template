#!/usr/bin/env bash
# Cria no repositório do squad: etiquetas, marcos e as 11 issues-mãe dos entregáveis.
# Com --com-project, cria também um GitHub Project com os campos do squad e põe as issues nele.
#
# Uso:
#   ./scripts/criar_quadro.sh --dry-run        mostra o que faria, sem criar nada
#   ./scripts/criar_quadro.sh                  etiquetas, marcos e issues
#   ./scripts/criar_quadro.sh --com-project    tudo acima e o Project (pede: gh auth refresh -s project)
#   ./scripts/criar_quadro.sh --repo dono/repositorio
#
# Pode rodar de novo: o que já existe é mantido.
set -euo pipefail

DRY=0
COM_PROJECT=0
REPO=""
while [ $# -gt 0 ]; do
  case "$1" in
    --dry-run) DRY=1 ;;
    --com-project) COM_PROJECT=1 ;;
    --repo) REPO="$2"; shift ;;
    -h|--help) sed -n '2,10p' "$0"; exit 0 ;;
    *) echo "Opção desconhecida: $1" >&2; exit 2 ;;
  esac
  shift
done

command -v gh >/dev/null || { echo "Instale o GitHub CLI: https://cli.github.com" >&2; exit 1; }
if [ -z "$REPO" ]; then
  REPO="$(gh repo view --json nameWithOwner -q .nameWithOwner)"
fi
DONO="${REPO%%/*}"
echo "Repositório: $REPO"
[ "$DRY" = 1 ] && echo "(dry-run: nada será criado)"

faz() {
  if [ "$DRY" = 1 ]; then echo "  [faria] $*" >&2; else "$@"; fi
}

# ---------- etiquetas ----------
echo "Etiquetas"
etiqueta() { faz gh label create "$1" --repo "$REPO" --color "$2" --description "$3" --force >/dev/null; [ "$DRY" = 1 ] || echo "  $1"; }
etiqueta "frente: negócio" "D3B0E8" "Entendimento do negócio e estudo do público"
etiqueta "frente: score"   "7E3FA6" "Score de cobrança"
etiqueta "frente: régua"   "F2C46D" "Régua de cobrança"
etiqueta "frente: agente"  "58A6FF" "Agente de IA"
etiqueta "frente: todas"   "8D9199" "Documentação, PPT e repositório"
etiqueta "fase: qualificação" "BFFC83" "Entrega até 11/01/2027, 23h59"
etiqueta "fase: final"        "2C4A12" "Defesa final, fev/2027"
etiqueta "tipo: entregável"   "16181C" "Issue-mãe de um dos 11 entregáveis"
for n in 01 02 03 04 05 06 07 08 09 10 11; do
  etiqueta "entregável: $n" "ECEAE3" "Entregável $n"
done

# ---------- marcos ----------
echo "Marcos"
marco() {
  local titulo="$1" prazo="$2" descricao="$3"
  if gh api "repos/$REPO/milestones?state=all&per_page=100" -q '.[].title' | grep -qxF "$titulo"; then
    echo "  $titulo (já existe)"
    return
  fi
  if [ -n "$prazo" ]; then
    faz gh api "repos/$REPO/milestones" -f title="$titulo" -f due_on="$prazo" -f description="$descricao" >/dev/null
  else
    faz gh api "repos/$REPO/milestones" -f title="$titulo" -f description="$descricao" >/dev/null
  fi
  [ "$DRY" = 1 ] || echo "  $titulo"
}
marco "Qualificação" "2027-01-11T12:00:00Z" "Entrega até 11/01/2027, 23h59 (Brasília). Banca em 12/01."
marco "Defesa final" "" "Banca de defesa final em fev/2027."

# ---------- issues-mãe ----------
echo "Issues-mãe dos entregáveis"
existentes="$(gh issue list --repo "$REPO" --state all --limit 500 --json title -q '.[].title' || true)"
entregavel() {
  local n="$1" nome="$2" frente="$3" onde="$4" cobra="$5"
  local titulo="[$n] $nome"
  if printf '%s\n' "$existentes" | grep -qxF "$titulo"; then
    echo "  $titulo (já existe)"
    return
  fi
  local corpo
  corpo="$(printf '### O que a banca cobra\n\n%s\n\n### Onde fica no repositório\n\n%s\n\n### Pronto para a banca quando\n\n- [ ] todas as sub-issues fechadas\n- [ ] link no mapa de entregáveis do README\n- [ ] revisado por alguém de outra frente\n' "$cobra" "$onde")"
  faz gh issue create --repo "$REPO" --title "$titulo" --body "$corpo" \
    --label "tipo: entregável" --label "entregável: $n" --label "frente: $frente" --label "fase: qualificação" \
    --milestone "Qualificação" >/dev/null
  [ "$DRY" = 1 ] || echo "  $titulo"
}
entregavel 01 "Entendimento do negócio e estudo do público" "negócio" "docs/01-negocio" "Problema, indicadores e hipóteses; perfil e comportamento de pagamento dos clientes em atraso."
entregavel 02 "Books de variáveis" "score" "docs/02-books e src/dados" "Todas as variáveis criadas, organizadas e documentadas (fonte, regra e descrição)."
entregavel 03 "Variáveis do modelo" "score" "docs/03-variaveis" "Apenas as variáveis selecionadas para o modelo, com o critério de seleção."
entregavel 04 "Bases do modelo" "score" "Object Storage (fora do Git); código em src/dados" "Base de treino, base de teste (out-of-sample) e base out-of-time, com as variáveis do modelo."
entregavel 05 "Modelo de ML" "score" "src/modelo" "Modelo baseline com validação inicial do score de cobrança."
entregavel 06 "Código de escoragem" "score" "src/modelo" "Recebe a base dos books, trata e escora o modelo, de forma reprodutível."
entregavel 07 "Arquitetura de dados" "score" "docs/07-arquitetura" "Proposta de fluxo dos dados: origem, processamento, books, modelo e consumo."
entregavel 08 "Régua de cobrança" "régua" "docs/08-regua e src/regua" "Desenho da régua por segmento: canal, momento e frequência."
entregavel 09 "Agente de IA" "agente" "docs/09-agente e src/agente" "Desenho da Frente 3 e plano para a final, com os próximos passos estruturados."
entregavel 10 "Documentação e PPT" "todas" "docs/10-entrega" "Documento PDF ou Word com premissas, decisões, método e resultados; PPT enviado junto."
entregavel 11 "Código no GitHub" "todas" "este repositório" "Todos os códigos documentados; link enviado à coordenação na data de entrega."

# ---------- Project ----------
if [ "$COM_PROJECT" = 1 ]; then
  echo "Project"
  if [ "$DRY" = 1 ]; then
    echo "  [faria] gh project create, campos Frente, Entregável, Fase e Tamanho, link com $REPO e as 11 issues"
  else
    titulo_projeto="Squad · Super Hackathon 2026"
    numero="$(gh project create --owner "$DONO" --title "$titulo_projeto" --format json -q .number)"
    echo "  criado: $titulo_projeto (#$numero)"
    gh project field-create "$numero" --owner "$DONO" --name "Frente" --data-type SINGLE_SELECT \
      --single-select-options "Negócio,Score,Régua,Agente,Todas" >/dev/null
    gh project field-create "$numero" --owner "$DONO" --name "Entregável" --data-type SINGLE_SELECT \
      --single-select-options "01 Negócio,02 Books,03 Variáveis,04 Bases,05 Modelo,06 Escoragem,07 Arquitetura,08 Régua,09 Agente,10 Documentação e PPT,11 GitHub" >/dev/null
    gh project field-create "$numero" --owner "$DONO" --name "Fase" --data-type SINGLE_SELECT \
      --single-select-options "Qualificação,Final" >/dev/null
    gh project field-create "$numero" --owner "$DONO" --name "Tamanho" --data-type SINGLE_SELECT \
      --single-select-options "P,M,G" >/dev/null
    echo "  campos: Frente, Entregável, Fase, Tamanho"
    gh project link "$numero" --owner "$DONO" --repo "$REPO" >/dev/null
    gh issue list --repo "$REPO" --label "tipo: entregável" --state open --limit 50 --json url -q '.[].url' |
      while read -r url; do gh project item-add "$numero" --owner "$DONO" --url "$url" >/dev/null; done
    echo "  issues-mãe adicionadas ao Project"
    echo "  Falta na interface: visões Quadro, Tabela e Linha do tempo, e os Workflows de 'Done'."
  fi
fi

echo "Pronto."
