from datetime import date, datetime, timezone
from unittest.mock import patch
from uuid import uuid4

from tests.test_case import TestCase

from fitness.app.entities import Profile, Session, User
from fitness.app.entities.errors import InvalidPasswordValue, MissingPassword
from fitness.app.entities.user import Password


class TestUserEntity(TestCase):
    def test_initializes_fields(self):
        user_id = uuid4()
        created_at = datetime(2024, 1, 1, tzinfo=timezone.utc)
        updated_at = datetime(2024, 1, 2, tzinfo=timezone.utc)
        password = Password('hash', 'salt')

        user = User(
            names='Ada',
            last_names='Lovelace',
            email='ada@example.com',
            id=user_id,
            password=password,
            created_at=created_at,
            updated_at=updated_at
        )

        self.assertEqual(user.id, user_id)
        self.assertEqual(user.names, 'Ada')
        self.assertEqual(user.last_names, 'Lovelace')
        self.assertEqual(user.email, 'ada@example.com')
        self.assertIs(user.password, password)
        self.assertEqual(user.created_at, created_at)
        self.assertEqual(user.updated_at, updated_at)

    def test_add_password_requires_exactly_one_value(self):
        user = User('Ada', 'Lovelace', 'ada@example.com')

        with self.assertRaises(MissingPassword):
            user.add_password()

        with self.assertRaises(InvalidPasswordValue):
            user.add_password('secret', Password('hash', 'salt'))

    def test_add_password_encodes_and_verifies_raw_password(self):
        user = User('Ada', 'Lovelace', 'ada@example.com')

        user.add_password(raw_password='secret')

        self.assertIsInstance(user.password, Password)
        self.assertTrue(user.does_password_match('secret'))
        self.assertFalse(user.does_password_match('incorrect'))


class TestProfileEntity(TestCase):
    def test_initializes_fields(self):
        profile_id = uuid4()
        user_id = uuid4()
        created_at = datetime(2024, 1, 1, tzinfo=timezone.utc)
        updated_at = datetime(2024, 1, 2, tzinfo=timezone.utc)
        birthdate = date(1990, 6, 15)

        profile = Profile(
            name='Ada',
            sex='female',
            birthdate=birthdate,
            id=profile_id,
            height=1.65,
            weight=60.5,
            user_id=user_id,
            created_at=created_at,
            updated_at=updated_at
        )

        self.assertEqual(profile.id, profile_id)
        self.assertEqual(profile.name, 'Ada')
        self.assertEqual(profile.sex, 'female')
        self.assertEqual(profile.birthdate, birthdate)
        self.assertEqual(profile.height, 1.65)
        self.assertEqual(profile.weight, 60.5)
        self.assertEqual(profile.user_id, user_id)
        self.assertEqual(profile.created_at, created_at)
        self.assertEqual(profile.updated_at, updated_at)

    def test_age_accounts_for_whether_birthday_has_passed(self):
        with patch('fitness.app.entities.profile.datetime') as mock_datetime:
            mock_datetime.now.return_value.date.return_value = date(2024, 6, 14)

            birthday_not_reached = Profile(
                name='Ada',
                sex='female',
                birthdate=date(1990, 6, 15)
            )
            birthday_reached = Profile(
                name='Grace',
                sex='female',
                birthdate=date(1990, 6, 14)
            )

            self.assertEqual(birthday_not_reached.age, 33)
            self.assertEqual(birthday_reached.age, 34)


class TestSessionEntity(TestCase):
    def test_initializes_fields(self):
        session_id = uuid4()
        user_id = uuid4()
        expires_at = datetime(2024, 2, 1, tzinfo=timezone.utc)
        created_at = datetime(2024, 1, 1, tzinfo=timezone.utc)
        updated_at = datetime(2024, 1, 2, tzinfo=timezone.utc)

        session = Session(
            user_id=user_id,
            id=session_id,
            expires_at=expires_at,
            is_active=True,
            token='token',
            created_at=created_at,
            updated_at=updated_at
        )

        self.assertEqual(session.id, session_id)
        self.assertEqual(session.user_id, user_id)
        self.assertEqual(session.expires_at, expires_at)
        self.assertTrue(session.is_active)
        self.assertEqual(session.token, 'token')
        self.assertEqual(session.created_at, created_at)
        self.assertEqual(session.updated_at, updated_at)

    def test_optional_fields_default_to_none_and_inactive(self):
        session = Session(user_id=uuid4())

        self.assertIsNone(session.id)
        self.assertIsNone(session.expires_at)
        self.assertFalse(session.is_active)
        self.assertIsNone(session.token)
        self.assertIsNone(session.created_at)
        self.assertIsNone(session.updated_at)
