from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.schema import Column, ForeignKey, Table
from sqlalchemy.sql.expression import text
from sqlalchemy.sql.functions import now
from sqlalchemy.types import Date, DateTime, Integer, Numeric, String

from database.metadata import metadata

Profiles = Table(
    'profiles',
    metadata,
    Column('id', UUID, primary_key=True, server_default=text('gen_random_uuid()')),
    Column('name', String(256), nullable=False),
    Column('birthdate', Date),
    Column('height', Numeric(8, 2)),
    Column('weight', Integer),
    Column('sex', String(10)),
    Column('user_id', UUID, ForeignKey('users.id'), nullable=True, unique=True),
    Column('created_at', DateTime, server_default=now(), nullable=False),
    Column('updated_at', DateTime, server_default=now(), onupdate=now(), nullable=False)
)
