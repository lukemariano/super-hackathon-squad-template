# Squad [N] · Super Hackathon 2026

> Modelo de repositório para squads de dados. Troque tudo que está entre colchetes e apague esta linha.

**O problema em três linhas.** [Quem cobrar primeiro, como cobrar e como escalar a cobrança de uma concessionária de saneamento, recuperando mais com menor custo de contato.]

---

## Mapa dos entregáveis

| Nº | Entregável | Frente | Onde está |
| :-- | :-- | :-- | :-- |
| 01 | Entendimento do negócio e estudo do público | Negócio | [`docs/01-negocio`](docs/01-negocio) |
| 02 | Books de variáveis | Score | [`docs/02-books`](docs/02-books) e [`src/dados`](src/dados) |
| 03 | Variáveis do modelo | Score | [`docs/03-variaveis`](docs/03-variaveis) |
| 04 | Bases do modelo (treino, teste e out-of-time) | Score | Object Storage, fora do Git. Código em [`src/dados`](src/dados) |
| 05 | Modelo de ML | Score | [`src/modelo`](src/modelo) |
| 06 | Código de escoragem | Score | [`src/modelo`](src/modelo) |
| 07 | Arquitetura de dados | Score | [`docs/07-arquitetura`](docs/07-arquitetura) |
| 08 | Régua de cobrança | Régua | [`docs/08-regua`](docs/08-regua) e [`src/regua`](src/regua) |
| 09 | Agente de IA | Agente | [`docs/09-agente`](docs/09-agente) e [`src/agente`](src/agente) |
| 10 | Documentação e PPT | Todas | [`docs/10-entrega`](docs/10-entrega) |
| 11 | Código no GitHub | Todas | este repositório |

## Por que existe

| Pilar | O que a solução move | Número |
| :-- | :-- | :-- |
| Receita | [recuperar mais da dívida em atraso] | [R$ a mais que a régua atual] |
| Custo | [gastar menos por real recuperado] | [custo de contato por R$] |
| Vida | [menos contato inútil; analista simula em minutos] | [minutos por simulação] |

Detalhe e fontes em [`docs/01-negocio`](docs/01-negocio).

## Como rodar do zero

```bash
git clone [url-do-repositorio] && cd [pasta]
python -m venv .venv && source .venv/bin/activate
make instalar          # dependências + checagens a cada commit
cp .env.example .env   # preencha os caminhos; nunca faça commit do .env
make reproduzir        # do dado bruto ao score
make testar            # testes, inclusive de vazamento
```

> Teste de fogo: alguém de fora do squad clona o repositório e roda tudo só com este README.

## O que vem pronto neste modelo

| Nível | Peça | Onde |
| :-- | :-- | :-- |
| 1 · Organização | Quadro, 11 issues-mãe, modelos de issue e PR | `scripts/criar_quadro.sh`, `.github/` |
| 2 · Engenharia | CI que barra dado e senha, pre-commit, testes de vazamento, `make` | `.github/workflows/ci.yml`, `tests/`, `Makefile` |
| 3 · IA com intenção | Agente em que a ferramenta calcula e a IA comunica, avaliação com meta, custo por resposta, Langfuse | `src/agente/`, `evals/`, `docs/09-agente/` |

## Arquitetura

[Uma imagem em `docs/07-arquitetura/` com origem, camadas, books, modelo e consumo.]

## Decisões e premissas

Cada decisão importante vira um arquivo curto em [`docs/decisoes`](docs/decisoes): grão, janelas, exclusões, premissas de custo.

| Nº | Decisão |
| :-- | :-- |
| [0001](docs/decisoes/0001-exemplo-grao-da-base-ancora.md) | [Exemplo] Grão da base âncora |

## Time

| Pessoa | Papel | Frente |
| :-- | :-- | :-- |
| [nome] | Líder | [frente] |
| [nome] | Dono do quadro | [frente] |
| [nome] | Guardião do repositório | [frente] |
| [nome] | Líder de frente | [Negócio, Score, Régua ou Agente] |
| [nome] | Documentação e PPT | Todas |

Como trabalhamos: [`CONTRIBUTING.md`](CONTRIBUTING.md).

---

## Usando este modelo (apague esta seção depois)

1. **Use this template → Create a new repository.** Crie o repositório do squad (privado ou público, como a coordenação pedir).
2. **Crie o quadro de trabalho.** Com o [GitHub CLI](https://cli.github.com) logado:
   ```bash
   ./scripts/criar_quadro.sh --dry-run          # mostra o que vai criar
   ./scripts/criar_quadro.sh                    # etiquetas, marcos e as 11 issues-mãe
   ./scripts/criar_quadro.sh --com-project      # também cria o Project com os campos
   ```
   O `--com-project` pede a permissão de projetos: `gh auth refresh -s project`.
3. **Monte as visões do Project** na interface: Quadro (agrupado por Status), Tabela (agrupada por Entregável) e Linha do tempo até 11/01. Em *Workflows*, deixe ligados "Item closed → Done" e "Pull request merged → Done".
4. **Proteja a main.** Settings → Branches → Add rule: exigir pull request com 1 aprovação antes do merge.
5. **Convide o squad** e ajuste o [`CODEOWNERS`](.github/CODEOWNERS) com quem revisa cada pasta.
