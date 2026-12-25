from datetime import datetime

from freezegun import freeze_time

from tests import TestCase
from fitness.app.entities.profile import Profile


class ProfileTest(TestCase):
    def test_age(self):
        with freeze_time('2026-12-15'):
            profile = Profile(
                'Jon',
                'male',
                datetime(2000, 12, 15)
            )

            self.assert_that(profile.age).is_equal_to(26)
