# Ficha do modelo (model card)

| Campo | Preencha |
| :-- | :-- |
| Nome e versão | [score-cobranca v1 · commit abc1234] |
| Decisão que apoia | [Quem cobrar primeiro] |
| Pilar de negócio | [Receita: R$ recuperado a mais] |
| Alvo | [Pagou em até 30 dias após a data de referência] |
| Bases | [Treino jan–jun/24 · Teste jan–jun/24 · OOT jul–ago/24] |
| Métricas | [KS, AUC e Gini em teste e OOT] |
| Ganho de negócio | [R$ recuperado no top 20 %, comparado com a ordem atual] |
| Limites | [Clientes sem histórico; mudança de tarifa] |
| Vazamento | [Teste em tests/test_vazamento.py passando] |
| Reproduzir | `make reproduzir` |
| Dono | [nome] |
