from typing import Union

from .memory import InMemoryDatabase
from .sql import SQLDatabase

Database = Union[InMemoryDatabase, SQLDatabase]
