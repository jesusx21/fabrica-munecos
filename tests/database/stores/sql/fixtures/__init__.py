from sqlalchemy.ext.asyncio import AsyncEngine

from .users import user_fixtures

fixtures_mapped = {
    'users': user_fixtures
}


async def load_fixtures(engine: AsyncEngine, *args: str):
    for fixture_name in args:
        fixture = fixtures_mapped[fixture_name]

        statement = fixture['table'] \
            .insert() \
            .values(fixture['data'])

        async with engine.begin() as connection:
            await connection.execute(statement)
