# Fitness Machine

API server for Fitness Machine, built with Falcon and PostgreSQL.

## Requirements

- Python 3.9 or later
- GNU Make
- PostgreSQL (to run the server with the default SQL configuration)

On macOS, install Make and PostgreSQL with Homebrew:

```sh
brew install make postgresql
```

## Installation

From the project root, create and activate a virtual environment:

```sh
python3 -m venv .venv
source .venv/bin/activate
```

Install the development dependencies, including the common and test dependencies:

```sh
make install-dev
```

### Add a dependency

Use the Makefile targets to install a package and automatically register its installed version in the appropriate requirements file. Run one command per package:

```sh
# Application dependency: adds it to requirements/common.txt
make install httpx

# Development or test dependency: adds it to requirements/dev.txt
make install-dev pytest
```

The package is installed in the active Python environment and recorded with a pinned version.

Create the configuration file:

```sh
cp config.sample.ini config.ini
```

The sample configuration uses PostgreSQL, the `postgres` user, and the `fitness_dev` database. Update `config.ini` if your setup uses different values, then create the database:

```sh
createdb fitness_dev
```

Apply the database migrations:

```sh
make migration-run
```

## Run the server

With the virtual environment activated and PostgreSQL available, start the development server:

```sh
make start-dev
```

This starts Uvicorn with automatic reload. The API is available at `http://127.0.0.1:8000`; the health check endpoint is `http://127.0.0.1:8000/api/v1/health`.

## Run tests

Run the test suite with:

```sh
make test
```

This uses nose2 and the test discovery configuration in `nose2.cfg`.

## Other commands

- `make install`: installs the development dependencies.
- `make install-prod`: installs production dependencies if `requirements/production.txt` exists.
- `make lint`: runs Flake8.
- `make migration-create`: prompts for a message and creates a migration.
- `make rollback-run REVISION=-1`: rolls back a migration (set `REVISION` to choose another revision).
