from datetime import date

from src.dados.vazamento import oot_depois_do_treino, variaveis_do_futuro


def test_variavel_posterior_a_referencia_e_vazamento():
    ultima = {"atraso_medio_6m": date(2024, 5, 31), "pagou_no_mes_seguinte": date(2024, 7, 10)}
    futuras = variaveis_do_futuro(ultima, data_referencia=date(2024, 6, 1))
    assert futuras == ["pagou_no_mes_seguinte"]


def test_oot_precisa_comecar_depois_do_treino():
    treino = [date(2024, 1, 1), date(2024, 6, 30)]
    assert oot_depois_do_treino(treino, [date(2024, 7, 1)])
    assert not oot_depois_do_treino(treino, [date(2024, 6, 15)])


# Troquem pelo teste de verdade do squad, lendo o book gerado em src/dados:
# def test_book_sem_vazamento():
#     ultima = ler_ultima_data_por_variavel(caminho_do_book)
#     assert variaveis_do_futuro(ultima, DATA_REFERENCIA) == []
