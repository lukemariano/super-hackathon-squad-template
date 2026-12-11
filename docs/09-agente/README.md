# 09 · Agente de IA

## A regra de ouro: a ferramenta calcula, a IA comunica

O LLM escolhe qual ferramenta chamar e explica o resultado em português. **Nenhum número nasce no LLM.** Toda conta mora em [`src/agente/ferramentas.py`](../../src/agente/ferramentas.py): Python determinístico, testado, igual toda vez. O agente confere que cada número do texto final saiu da ferramenta (`numeros_inventados`) e só chama ferramenta da lista `FERRAMENTAS`.

Por quê: um LLM fazendo conta erra de um jeito plausível. Na cobrança, um número errado vira régua errada, custo de contato jogado fora e cliente incomodado à toa.

## O que o agente faz e o que não faz

| Faz | Não faz |
| :-- | :-- |
| Simula régua por canal e compara canais | Decide sozinho quem será cobrado |
| Explica o resultado para o analista | Inventa número, taxa ou custo |
| Recusa pergunta fora das ferramentas | Mostra dado pessoal de cliente |

## Avaliação

[`evals/casos.jsonl`](../../evals/casos.jsonl) guarda perguntas com a resposta esperada. `python evals/rodar_evals.py --llm roteiro` roda no CI; `make avaliar` roda com o LLM de verdade antes de cada banca. Meta de acerto: [90 %]. Todo erro encontrado vira um caso novo.

## Observabilidade (Langfuse)

Com `LANGFUSE_PUBLIC_KEY`, `LANGFUSE_SECRET_KEY` e `LANGFUSE_HOST` no `.env` e `pip install langfuse`, cada resposta vira um trace: pergunta, ferramenta, argumentos, texto, tokens, custo e latência. É assim que se responde "por que o agente disse isso?" e "quanto custou o dia de ontem?". Não enviem dado da 4C para o Langfuse em nuvem sem a coordenação aprovar: usem perguntas sintéticas ou o Langfuse rodando na OCI.

## Custo

Metas e alertas em [`finops.md`](finops.md).

## Guardrails e LGPD

- Dado da 4C não sai do ambiente aprovado: nem em prompt de ferramenta externa, nem em bot de WhatsApp, nem em print.
- Pergunta sobre pessoa específica (CPF, nome, endereço) é recusada.
- Tom de abordagem: [regras de linguagem com o cliente devedor].
