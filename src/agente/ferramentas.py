"""Ferramentas do agente: todo número sai daqui, nunca do LLM.

O LLM escolhe a ferramenta e explica o resultado em português. A conta é
Python determinístico, testado e igual toda vez. Os custos e taxas abaixo são
EXEMPLOS: troquem pelos números da 4C Digital e registrem a fonte em
docs/decisoes.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass

# [EXEMPLO] custo por contato e taxa de resposta por canal
CUSTO_POR_CONTATO = {"sms": 0.05, "whatsapp": 0.08, "email": 0.01, "ligacao": 2.50}
TAXA_DE_RESPOSTA = {"sms": 0.04, "whatsapp": 0.09, "email": 0.02, "ligacao": 0.18}


@dataclass(frozen=True)
class Simulacao:
    canal: str
    clientes: int
    receita_esperada: float
    custo: float
    ganho_liquido: float
    retorno_por_real: float


def simular_regua(canal: str, clientes: int, valor_medio_em_aberto: float) -> dict:
    """Receita esperada, custo e retorno de acionar `clientes` por um canal."""
    if canal not in CUSTO_POR_CONTATO:
        raise ValueError(f"canal desconhecido: {canal}")
    if clientes <= 0 or valor_medio_em_aberto <= 0:
        raise ValueError("clientes e valor médio precisam ser positivos")
    receita = round(clientes * TAXA_DE_RESPOSTA[canal] * valor_medio_em_aberto, 2)
    custo = round(clientes * CUSTO_POR_CONTATO[canal], 2)
    retorno = round(receita / custo, 2) if custo else 0.0
    return asdict(Simulacao(canal, clientes, receita, custo, round(receita - custo, 2), retorno))


def comparar_canais(clientes: int, valor_medio_em_aberto: float) -> dict:
    """Simula todos os canais e aponta o de maior ganho líquido (receita menos custo).

    Não é o de maior retorno por real: o e-mail custa quase nada e devolve muito
    por real gasto, mas traz pouca receita. A decisão de negócio olha o líquido.
    """
    simulacoes = [simular_regua(c, clientes, valor_medio_em_aberto) for c in CUSTO_POR_CONTATO]
    melhor = max(simulacoes, key=lambda s: s["ganho_liquido"])
    return {"melhor_canal": melhor["canal"], "simulacoes": simulacoes}


# A lista fechada do que o agente pode chamar. Fora dela, ele não faz.
FERRAMENTAS = {
    "simular_regua": simular_regua,
    "comparar_canais": comparar_canais,
}
