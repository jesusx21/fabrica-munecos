from sqlalchemy.ext.asyncio import create_async_engine

from .errors import DatabaseDriverNotSupported
from .memory import InMemoryDatabase
from .sql import SQLDatabase
from config import Config

def get_database(config: Config):
    driver = config.get_database_driver()

    if driver == 'sql':
        sql_connection_uri = config.get_sql_database_connection_url()
        engine = create_async_engine(sql_connection_uri)

        return SQLDatabase(engine)
    elif driver == 'memory':
        return InMemoryDatabase()
    else:
        raise DatabaseDriverNotSupported(driver)
