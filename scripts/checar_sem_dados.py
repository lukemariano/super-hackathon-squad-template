"""Falha se algum arquivo versionado parece dado ou passa do tamanho limite.

Roda no CI e no pre-commit. O .gitignore evita o acidente; este script pega
o `git add -f` e o arquivo com extensão inesperada.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

EXTENSOES_PROIBIDAS = {
    ".parquet",
    ".csv",
    ".tsv",
    ".xlsx",
    ".xls",
    ".feather",
    ".arrow",
    ".pkl",
    ".joblib",
    ".onnx",
    ".db",
    ".duckdb",
    ".sqlite",
    ".gz",
    ".zip",
}
LIMITE_MB = 5


def arquivos_versionados() -> list[Path]:
    saida = subprocess.run(
        ["git", "ls-files", "-z"], capture_output=True, check=True, text=True
    ).stdout
    return [Path(p) for p in saida.split("\0") if p]


def problemas(arquivos: list[Path]) -> list[str]:
    achados = []
    for arquivo in arquivos:
        if arquivo.suffix.lower() in EXTENSOES_PROIBIDAS:
            achados.append(f"{arquivo}: extensão de dado ({arquivo.suffix})")
        elif arquivo.exists() and arquivo.stat().st_size > LIMITE_MB * 1024 * 1024:
            achados.append(f"{arquivo}: maior que {LIMITE_MB} MB")
    return achados


def main() -> int:
    achados = problemas(arquivos_versionados())
    if achados:
        print("Arquivos que não podem estar no Git:")
        for achado in achados:
            print(f"  - {achado}")
        print("Dado da 4C fica no Object Storage da OCI. Tire o arquivo do commit")
        print("e, se ele já entrou no histórico, chame a mentoria de engenharia.")
        return 1
    print(f"ok: {len(arquivos_versionados())} arquivos versionados, nenhum dado.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
