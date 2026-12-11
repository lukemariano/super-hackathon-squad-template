# Como trabalhamos

## O fluxo

1. **Toda tarefa nasce como issue**, com frente, entregável, fase, um responsável e o "pronto quando".
2. **Branch a partir da issue**, com o número no nome:
   ```bash
   git switch main && git pull
   git switch -c feat/14-book-pagamentos
   ```
3. **Commits pequenos**, no padrão abaixo.
4. **Pull request** com `Closes #14` na descrição. O modelo de PR traz o checklist.
5. **Revisão de alguém de outra frente.** Uma aprovação e o merge fecha a issue; o cartão vai para Feito sozinho.

Ninguém faz push direto na `main`.

## Nome de branch

`<tipo>/<numero-da-issue>-<assunto-curto>`: `feat/14-book-pagamentos`, `docs/3-estudo-do-publico`, `fix/22-join-com-data`.

## Mensagem de commit

`<tipo>(<escopo>): <o que muda, no presente>`

| Tipo | Quando |
| :-- | :-- |
| `feat` | algo novo: variável, script, etapa |
| `fix` | corrige um erro |
| `docs` | só texto: README, book, decisão |
| `refactor` | reorganiza sem mudar o resultado |
| `test` | checagem: grão, nulos, vazamento |
| `chore` | manutenção: dependências, pastas |

Escopos sugeridos: `negocio`, `dados`, `score`, `escoragem`, `regua`, `agente`, `docs`, `config`.

```text
feat(score): adiciona book de pagamentos l30d
fix(escoragem): usa a mesma função do treino
docs(negocio): registra premissa de custo por canal
test(dados): checa grão único da carteira
```

Evite: `update`, `ajustes`, `agora vai`, e misturar código e documentação no mesmo commit.

## Pull request

- **Pequeno:** uma ideia por PR. Se a descrição precisa de "e também", são dois PRs.
- **Revisado:** quem revisa lê, roda quando faz sentido e aprova ou pede mudança por escrito.
- **No mesmo dia:** PR parado é cartão parado.

## O que o robô confere

Cada PR roda o CI (`.github/workflows/ci.yml`): nenhum arquivo de dado, nenhuma senha no histórico (gitleaks), estilo (ruff), testes (inclusive de vazamento) e avaliação do agente. Vermelho não entra. Para pegar o problema antes do push, rode uma vez `make instalar`: ele liga os mesmos checks a cada commit (pre-commit).

## O que nunca entra no Git

- **Dados**, mesmo anonimizados (Parquet, CSV, Excel). Os dados são confidenciais e só circulam dentro do squad e da equipe do hackathon.
- **Senhas, chaves e credenciais da OCI.** Use `.env`, que já está no `.gitignore`.
- **Modelos e arquivos grandes** (`.pkl`, `.joblib`). Guarde no Object Storage e registre o caminho.

Se algo disso entrou num commit, apagar no commit seguinte não resolve: o arquivo continua no histórico. Avise o guardião do repositório antes de seguir.

## Ritmo da semana

| Quando | O quê | Duração |
| :-- | :-- | :-- |
| Segunda | Planejamento: cada pessoa puxa seus cartões | 20 min |
| Todo dia | Daily escrita no grupo: fiz, vou fazer, travou | 0 min |
| Quarta | Checkpoint por frente, com evidência | 30 min |
| Sexta | Demo interna: algo rodando de cada frente | 30 min |
| Véspera da banca | Checklist e ensaio do pitch | 1 h |

## Checklist da véspera

- [ ] Tudo da fase Qualificação em Feito, ou com o motivo escrito
- [ ] Clone limpo roda seguindo só o README
- [ ] Nenhum dado, senha ou modelo no histórico
- [ ] CI verde na main e `make avaliar` dentro das metas de acerto e custo
- [ ] Cada peça da solução com seu pilar e seu número na árvore de valor (`docs/01-negocio`)
- [ ] Main congelada com a tag `qualificacao-v1` (`git tag qualificacao-v1 && git push --tags`)
- [ ] PDF e PPT em `docs/10-entrega`
- [ ] Pitch ensaiado com o squad inteiro
- [ ] Link do repositório enviado à coordenação
- [ ] Entregue até 11/01, 23h59
