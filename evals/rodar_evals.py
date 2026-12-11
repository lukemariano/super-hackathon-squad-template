"""Avaliação do agente: perguntas fixas, resposta esperada, nota e custo.

    python evals/rodar_evals.py --llm roteiro   # no CI, custo zero
    python evals/rodar_evals.py --llm real      # antes da banca, com o LLM do squad

Falha (código 1) se o acerto ficar abaixo da meta ou o custo médio passar da meta.
Cada caso que falhar na banca vira uma linha nova em casos.jsonl.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.agente.agente import responder  # noqa: E402
from src.agente.llm import LLMReal, LLMRoteiro  # noqa: E402

META_ACERTO = 0.90
# [EXEMPLO] por resposta; definam a de vocês em docs/09-agente/finops.md
META_CUSTO_MEDIO_BRL = 0.02


def avaliar(llm) -> tuple[float, float, list[str]]:
    casos = [json.loads(linha) for linha in Path(__file__).with_name("casos.jsonl").open()]
    falhas, custo = [], 0.0
    for caso in casos:
        r = responder(caso["pergunta"], llm)
        custo += r.custo
        texto = r.texto.replace(".", "").replace(",", ".")
        motivos = []
        if r.ferramenta != caso["ferramenta"]:
            motivos.append(f"ferramenta {r.ferramenta}, esperada {caso['ferramenta']}")
        faltando = [t for t in caso["deve_conter"] if t not in texto and t not in r.texto]
        motivos += [f"faltou '{t}'" for t in faltando]
        motivos += r.alertas
        if motivos:
            falhas.append(f"{caso['pergunta']} → {'; '.join(motivos)}")
    return 1 - len(falhas) / len(casos), custo / len(casos), falhas


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--llm", choices=["roteiro", "real"], default="roteiro")
    llm = LLMRoteiro() if parser.parse_args().llm == "roteiro" else LLMReal()
    acerto, custo_medio, falhas = avaliar(llm)
    for falha in falhas:
        print(f"FALHOU: {falha}")
    print(
        f"acerto {acerto:.0%} (meta {META_ACERTO:.0%}) · custo médio R$ {custo_medio:.4f} "
        f"(meta R$ {META_CUSTO_MEDIO_BRL})"
    )
    return 0 if acerto >= META_ACERTO and custo_medio <= META_CUSTO_MEDIO_BRL else 1


if __name__ == "__main__":
    sys.exit(main())
