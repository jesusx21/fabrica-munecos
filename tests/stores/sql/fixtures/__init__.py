from tests.database.stores.sql.fixtures.profiles import profiles_fixtures
from tests.database.stores.sql.fixtures.users import user_fixtures
from tests.stores.sql.fixtures.sessions import sessions_data


class Fixtures:
	def __init__(self):
		self.profiles = profiles_fixtures['data']
		self.sessions = sessions_data
		self.users = user_fixtures['data']


fixtures = Fixtures()
