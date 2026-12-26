from datetime import date

from unittest.mock import patch

from tests import TestCase

from database.errors import DatabaseError
from database.stores.memory import InMemoryDatabase
from domain.errors import EmailAlreadyRegistered, CouldNotCreateUser
from domain.entities import Profile, User
from domain.entities.types import UserSex
from domain.create_user import CreateUser


class CreateUserTest(TestCase):
    def set_up(self):
        self.database = self.get_database()
        self.create_user = CreateUser(
            self.database,
            'jon@example.com',
            'password',
            'Jon',
            'Doe',
            date(1990, 1, 1),
            UserSex.MALE,
            173,
            84.0
        )

    async def test_returns_user_and_profile(self):
        user, profile = await self.create_user.execute()

        self.assertIsInstance(user, User)
        self.assertIsInstance(profile, Profile)
        self.assertEqual(profile.user_id, user.id)
        self.assertEqual(
            (user.names, user.last_names, user.email),
            ('Jon', 'Doe', 'jon@example.com')
        )
        self.assertEqual(profile.birthdate, date(1990, 1, 1))
        self.assertEqual(profile.height, 173)
        self.assertEqual(profile.weight, 84.0)
        self.assertTrue(user.does_password_match('password'))

    async def test_raises_error_on_duplicate_email(self):
        await self.create_user.execute()

        with self.assertRaises(EmailAlreadyRegistered):
            await self.create_user.execute()

    async def test_create_user_fails(self):
        with patch.object(self.database.users, 'create', side_effect=DatabaseError()):
            with self.assertRaises(CouldNotCreateUser):
                await self.create_user.execute()

    async def test_create_profile_fails(self):
        with patch.object(self.database.profiles, 'create', side_effect=DatabaseError()):
            with self.assertRaises(CouldNotCreateUser):
                await self.create_user.execute()
