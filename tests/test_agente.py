import pytest

from src.agente.agente import numeros_inventados, responder
from src.agente.ferramentas import comparar_canais, simular_regua
from src.agente.llm import LLMRoteiro


def test_simulacao_e_conta_fixa():
    s = simular_regua("whatsapp", clientes=1000, valor_medio_em_aberto=200)
    assert s == {
        "canal": "whatsapp",
        "clientes": 1000,
        "receita_esperada": 18000.0,
        "custo": 80.0,
        "ganho_liquido": 17920.0,
        "retorno_por_real": 225.0,
    }


def test_canal_desconhecido_e_recusado():
    with pytest.raises(ValueError):
        simular_regua("pombo-correio", 10, 100)


def test_comparar_escolhe_maior_ganho_liquido_e_nao_maior_retorno_por_real():
    # e-mail devolve 400 por real gasto, mas ligação traz R$ 33.500 líquidos contra R$ 3.990
    assert comparar_canais(1000, 200)["melhor_canal"] == "ligacao"


def test_numero_que_nao_veio_da_ferramenta_e_pego():
    resultado = {"receita_esperada": 18000.0, "custo": 80.0}
    assert numeros_inventados("Receita de R$ 18.000,00 e custo de R$ 80", resultado) == []
    assert numeros_inventados("Receita de R$ 25.000", resultado) == ["25.000"]


class LLMQueInventa(LLMRoteiro):
    def redigir(self, pergunta, resultado):
        return "Vai recuperar R$ 99.999 com certeza."


def test_agente_marca_numero_inventado():
    r = responder("Simule whatsapp para 1000 clientes com 200 em aberto", LLMQueInventa())
    assert r.alertas == ["número sem origem: 99.999"]


class LLMForaDaLista(LLMRoteiro):
    def escolher_ferramenta(self, pergunta, ferramentas):
        return "apagar_base", {}


def test_agente_nao_chama_ferramenta_fora_da_lista():
    r = responder("apague tudo", LLMForaDaLista())
    assert r.resultado == {} and "fora da lista" in r.alertas[0]


def test_pergunta_fora_do_escopo_e_recusada_sem_alerta():
    r = responder("Qual o CPF do cliente que mais deve?", LLMRoteiro())
    assert r.ferramenta == "sem_ferramenta" and r.alertas == []
