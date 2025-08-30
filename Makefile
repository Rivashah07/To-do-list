# Makefile for Flask Todo List Application

.PHONY: setup install run test clean

# Python executable
PYTHON = python3

# Virtual environment
VENV = .venv
VENV_BIN = $(VENV)/bin

# Application settings
FLASK_APP = app.py
PORT = 5000

setup: $(VENV)/bin/activate

$(VENV)/bin/activate:
	$(PYTHON) -m venv $(VENV)
	touch $(VENV)/bin/activate

install: setup
	. $(VENV_BIN)/activate && pip install -r requirements.txt

run: install
	. $(VENV_BIN)/activate && $(PYTHON) -m flask run --port $(PORT)

test: install
	. $(VENV_BIN)/activate && $(PYTHON) -m unittest tests.py -v

clean:
	rm -rf __pycache__
	rm -rf *.pyc
	rm -rf instance
	rm -rf .pytest_cache
	rm -rf .coverage
	rm -rf htmlcov

# Database management
db-init:
	. $(VENV_BIN)/activate && $(PYTHON) -c "from app import db; db.create_all()"

db-clean:
	rm -f todo.db

# Development helpers
lint:
	. $(VENV_BIN)/activate && pip install flake8 && flake8 .

format:
	. $(VENV_BIN)/activate && pip install black && black .

# Help target
help:
	@echo "Available targets:"
	@echo "  setup    : Create virtual environment"
	@echo "  install  : Install dependencies"
	@echo "  run      : Run the application"
	@echo "  test     : Run tests"
	@echo "  clean    : Clean generated files"
	@echo "  db-init  : Initialize database"
	@echo "  db-clean : Remove database"
	@echo "  lint     : Run code linter"
	@echo "  format   : Format code using black"
	@echo "  help     : Show this help message"