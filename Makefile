# Atalhos do squad. `make` sozinho lista os comandos.
.PHONY: ajuda instalar checar testar avaliar reproduzir

ajuda:
	@echo "make instalar    ambiente + ganchos de commit"
	@echo "make checar      estilo, dados e senhas (o mesmo que o CI roda)"
	@echo "make testar      testes, inclusive de vazamento"
	@echo "make avaliar     avaliação do agente com o LLM de verdade (custa dinheiro)"
	@echo "make reproduzir  do dado bruto ao score, numa linha"

instalar:
	pip install -r requirements.txt -r requirements-dev.txt
	pre-commit install

checar:
	python scripts/checar_sem_dados.py
	ruff check .

testar:
	pytest -q

avaliar:
	python evals/rodar_evals.py --llm real

reproduzir:
	@echo "[troque pelo pipeline do squad, por exemplo:]"
	@echo "python -m src.dados.gerar_book && python -m src.modelo.treinar && python -m src.modelo.escorar"
