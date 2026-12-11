"""Checagens de vazamento de dados (leakage) que viram teste automático.

Vazamento é o modelo enxergar, no treino, algo que só se sabe depois da data
de referência. O resultado parece ótimo no notebook e cai na banca.
"""

from __future__ import annotations

from collections.abc import Iterable
from datetime import date


def variaveis_do_futuro(
    ultima_data_por_variavel: dict[str, date], data_referencia: date
) -> list[str]:
    """Nomes das variáveis cuja informação mais recente é da data de referência ou depois."""
    return sorted(
        nome for nome, ultima in ultima_data_por_variavel.items() if ultima >= data_referencia
    )


def oot_depois_do_treino(datas_treino: Iterable[date], datas_oot: Iterable[date]) -> bool:
    """A base out-of-time precisa começar depois do último dia do treino."""
    return max(datas_treino) < min(datas_oot)
