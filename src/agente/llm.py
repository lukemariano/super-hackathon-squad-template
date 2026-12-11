"""Os dois LLMs do agente.

LLMRoteiro: regras fixas, custo zero. Serve para o CI e para os testes.
LLMReal: liguem aqui o provedor do squad (OCI Generative AI, OpenAI, Anthropic...).
Antes de ligar: dado da 4C não sai para ferramenta que a coordenação não aprovou.
"""

from __future__ import annotations

import re


class LLMRoteiro:
    custo_ultima_chamada = 0.0

    def escolher_ferramenta(self, pergunta: str, ferramentas: list[str]) -> tuple[str, dict]:
        achados = re.findall(r"\d[\d.,]*", pergunta)
        numeros = [float(n.replace(".", "").replace(",", ".")) for n in achados]
        clientes, valor = (int(numeros[0]), numeros[1]) if len(numeros) >= 2 else (1000, 100.0)
        texto = pergunta.lower()
        if "melhor canal" in texto or "qual canal" in texto:
            return "comparar_canais", {"clientes": clientes, "valor_medio_em_aberto": valor}
        for canal in ("whatsapp", "sms", "email", "ligacao", "ligação", "ligar"):
            if canal in texto:
                canal = "ligacao" if canal in ("ligação", "ligar") else canal
                return "simular_regua", {
                    "canal": canal,
                    "clientes": clientes,
                    "valor_medio_em_aberto": valor,
                }
        return "sem_ferramenta", {}

    def redigir(self, pergunta: str, resultado: dict) -> str:
        if "melhor_canal" in resultado:
            canal = resultado["melhor_canal"]
            melhor = next(s for s in resultado["simulacoes"] if s["canal"] == canal)
            return (
                f"O melhor canal é {canal}: ganho líquido esperado de "
                f"R$ {melhor['ganho_liquido']} (receita menos custo de contato)."
            )
        return (
            f"Acionando {resultado['clientes']} clientes por {resultado['canal']}, "
            f"a receita esperada é R$ {resultado['receita_esperada']} "
            f"com custo de R$ {resultado['custo']}."
        )


class LLMReal:
    custo_ultima_chamada = 0.0

    def escolher_ferramenta(self, pergunta: str, ferramentas: list[str]) -> tuple[str, dict]:
        raise NotImplementedError("Ligue o provedor do squad em src/agente/llm.py (tool calling).")

    def redigir(self, pergunta: str, resultado: dict) -> str:
        raise NotImplementedError("Peça ao LLM para explicar SÓ o resultado, sem fazer conta.")
