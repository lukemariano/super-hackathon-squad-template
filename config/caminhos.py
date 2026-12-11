"""Caminhos do projeto, lidos do .env. Nenhum caminho fixo no código."""

import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

DADOS_DIR = Path(os.environ["DADOS_DIR"])
SAIDA_DIR = Path(os.environ.get("SAIDA_DIR", "saida"))
