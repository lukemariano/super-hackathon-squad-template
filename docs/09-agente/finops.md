# FinOps do agente: cada centavo com meta

Custo sem meta não é custo, é surpresa. Para cada unidade de custo, definam a meta, o alerta e o que fazer quando passar.

| Unidade | Meta | Alerta | Se passar | Onde se mede |
| :-- | :-- | :-- | :-- | :-- |
| Custo por resposta do agente | [R$ 0,02] | [R$ 0,05] | Modelo menor para escolher ferramenta; cache de resposta | Langfuse |
| Custo do agente por mês | [R$ 50] | [80 % da meta] | Limitar chamadas por usuário | Langfuse + fatura |
| Custo de contato por R$ recuperado | [R$ 0,03] | [R$ 0,05] | Rever canal da régua | Simulação da régua |
| Custo de infraestrutura OCI por mês | [dentro do crédito] | [70 % do crédito] | Desligar o que não roda | Console da OCI |
| Custo da avaliação completa (`make avaliar`) | [R$ 1] | [R$ 3] | Reduzir casos repetidos | Saída do script |

**A conta que a banca entende:** custo do agente por mês ÷ horas de analista economizadas = custo por hora poupada. Comparem com o custo da hora do analista.

[EXEMPLO] Todos os valores entre colchetes são exemplos. Troquem pelos números do squad e registrem a fonte em `docs/decisoes`.
