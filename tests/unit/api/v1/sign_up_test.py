from tests.unit.api import TestCase


class TestSignUp(TestCase):
    def set_up(self):
        super().set_up()

        self.database = self.get_database()
        self.payload = {
            'names': 'Ana',
            'lastNames': 'Pérez',
            'birthdate': '2000-01-01',
            'email': 'ana@example.com',
            'password': 'password',
            'sex': 'female'
        }

    def test_create_user(self):
        result = self.simulate_post('/api/v1/sign-up', json=self.payload)

        self.assert_that(result.status_code).is_equal_to(201)
        self.assert_that(result.json).contains_only(
            'id',
            'name',
            'sex',
            'email',
            'birthdate',
            'height',
            'weight',
            'createdAt',
            'updatedAt'
        )

        user = result.json
        self.assert_that(user['id']).is_not_none()
        self.assert_that(user['name']).is_equal_to('Ana Pérez')
        self.assert_that(user['sex']).is_equal_to('female')
        self.assert_that(user['email']).is_equal_to('ana@example.com')
        self.assert_that(user['birthdate']).is_equal_to('2000-01-01')
        self.assert_that(user['height']).is_none()
        self.assert_that(user['weight']).is_none()
        self.assert_that(user['createdAt']).is_not_none()
        self.assert_that(user['updatedAt']).is_not_none()

    def test_create_user_rejects_duplicate_email(self):
        self.assert_that(
            self.simulate_post('/api/v1/sign-up', json=self.payload).status_code
        ).is_equal_to(201)

        result = self.simulate_post('/api/v1/sign-up', json=self.payload)

        self.assert_that(result.status_code).is_equal_to(409)
        self.assert_that(result.json['code']).is_equal_to('EMAIL_ALREADY_USED')

    def test_create_user_rejects_missing_fields(self):
        result = self.simulate_post('/api/v1/sign-up', json={'names': 'Obi-Wan'})

        self.assert_that(result.status_code).is_equal_to(400)
        self.assert_that(result.json['code']).is_equal_to('REQUEST_DATA_FAILED_VALIDATION')
