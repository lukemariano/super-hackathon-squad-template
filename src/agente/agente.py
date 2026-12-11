"""O agente: o LLM escolhe a ferramenta e redige; a ferramenta calcula.

Três travas:
1. só chama ferramenta da lista FERRAMENTAS;
2. todo número do texto final tem de existir no resultado da ferramenta;
3. cada resposta carrega o custo da chamada, para comparar com a meta.

Com Langfuse configurado no .env, cada resposta vira um trace com a
ferramenta, os argumentos, o texto, o custo e a latência.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from typing import Protocol

from src.agente.ferramentas import FERRAMENTAS

try:  # Langfuse é opcional: sem ele, o decorador não faz nada
    from langfuse import observe
except ImportError:  # pragma: no cover
    try:
        from langfuse.decorators import observe
    except ImportError:

        def observe(*_args, **_kwargs):
            def decorador(funcao):
                return funcao

            return decorador


class LLM(Protocol):
    custo_ultima_chamada: float

    def escolher_ferramenta(self, pergunta: str, ferramentas: list[str]) -> tuple[str, dict]: ...

    def redigir(self, pergunta: str, resultado: dict) -> str: ...


@dataclass
class Resposta:
    texto: str
    ferramenta: str
    resultado: dict
    custo: float = 0.0
    alertas: list[str] = field(default_factory=list)


NUMERO = re.compile(r"\d+(?:[.,]\d+)*")
MILHAR = re.compile(r"^\d{1,3}(?:\.\d{3})+$")


def _como_float(numero: str) -> float:
    """Lê 1.234,5 e 1234.5 do mesmo jeito."""
    if "," in numero:
        return float(numero.replace(".", "").replace(",", "."))
    if MILHAR.match(numero):
        return float(numero.replace(".", ""))
    return float(numero)


def numeros_inventados(texto: str, resultado: dict) -> list[str]:
    """Números do texto que não saíram do resultado da ferramenta."""
    conhecidos = {round(float(n), 2) for n in NUMERO.findall(json.dumps(resultado))}
    return [n for n in NUMERO.findall(texto) if round(_como_float(n), 2) not in conhecidos]


@observe(name="agente-cobranca")
def responder(pergunta: str, llm: LLM) -> Resposta:
    nome, argumentos = llm.escolher_ferramenta(pergunta, list(FERRAMENTAS))
    custo = llm.custo_ultima_chamada
    if nome == "sem_ferramenta":  # recusa: a pergunta não cabe em nenhuma ferramenta
        return Resposta("Não sei responder isso com as ferramentas que tenho.", nome, {}, custo)
    if nome not in FERRAMENTAS:
        return Resposta(
            "Não sei responder isso com as ferramentas que tenho.",
            nome,
            {},
            custo,
            [f"ferramenta fora da lista: {nome}"],
        )
    resultado = FERRAMENTAS[nome](**argumentos)
    texto = llm.redigir(pergunta, resultado)
    custo += llm.custo_ultima_chamada
    alertas = [f"número sem origem: {n}" for n in numeros_inventados(texto, resultado)]
    return Resposta(texto, nome, resultado, round(custo, 6), alertas)
