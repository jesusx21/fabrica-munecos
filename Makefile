PYTHON ?= python
ALEMBIC ?= $(PYTHON) -m alembic -c alembic.ini
PIP ?= $(PYTHON) -m pip

install:
	@$(PIP) install -r requirements/common.txt

install-dev:
	@$(PIP) install -r requirements/dev.txt

run-migrations:
	$(ALEMBIC) upgrade head

test:
	@mkdir -p .build/pycache
	PYTHONPYCACHEPREFIX=$$(pwd)/.build/pycache $(PYTHON) -m nose2
