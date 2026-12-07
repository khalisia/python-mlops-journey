
.PHONY: help run test clean

help:
	@echo "Available commands:"
	@echo "make run   - Run the Python application"
	@echo "make test  - Run Python tests"
	@echo "make clean - Remove Python cache files"

run:
	py main.py

test:
	py -m pytest

clean:
	@echo "Cleaning Python cache files..."
	powershell -Command "Get-ChildItem -Directory -Filter __pycache__ -Recurse | Remove-Item -Recurse -Force"
