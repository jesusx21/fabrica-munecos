import os
from configparser import ConfigParser

DEFAULT_DRIVER = 'asyncpg'


class Config(ConfigParser):
    def __init__(self, config_file: str = 'config.ini'):
        super().__init__(os.environ)

        self._config_file_path = config_file
        self.read(config_file)

    def get_database_driver(self) -> str:
        return self.get('database', 'driver')


    def get_database_name(self) -> str:
        return self.get('database', 'database')

    def get_sql_database_connection_url(self, driver: str = DEFAULT_DRIVER) -> str:
        host = self.get('database', 'host', fallback='localhost')
        port = self.getint('database', 'port', fallback=5432)
        username = self.get('database', 'username', fallback='postgres')
        password = self.get('database', 'password', fallback=None)

        postgres_uri = f'postgresql+{driver}://{username}'

        if password:
            postgres_uri += f':{password}'

        return f'{postgres_uri}@{host}:{port}/{self.get_database_name()}'
