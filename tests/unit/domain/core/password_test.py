from tests import TestCase

from domain.core import Password


class PasswordTest(TestCase):
    def set_up(self):
        self.password = Password.encode('correct_password')

    def test_return_true_when_password_is_correct(self):
        self.assertTrue(
            self.password.verify('correct_password')
        )

    def test_return_false_when_password_is_incorrect(self):
        self.assertFalse(
            self.password.verify('incorrect_password')
        )
