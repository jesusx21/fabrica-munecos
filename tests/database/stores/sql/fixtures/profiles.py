from datetime import date
from uuid import uuid4

from . import constants

from database.tables import Profiles
from domain.entities.types import UserSex

profile_fixtures = {
    'table': Profiles,
    'data': [
        {
            'id': uuid4(),
            'name': 'Juanito',
            'birthdate': date(1990, 5, 12),
            'height': 1_75,
            'weight': 78.50,
            'sex': UserSex.MALE.value,
            'user_id': None
        },
        {
            'id': constants.WITH_USER_PROFILE_ID,
            'name': 'Mary',
            'birthdate': date(1988, 9, 23),
            'height': 1_62,
            'weight': 60.00,
            'sex': UserSex.FEMALE.value,
            'user_id': constants.USER_ID
        },
        {
            'id': constants.WITHOUT_USER_PROFILE_ID,
            'name': 'Luisito',
            'birthdate': date(1995, 1, 8),
            'height': 1_80,
            'weight': 85.30,
            'sex': UserSex.MALE.value,
            'user_id': None
        },
        {
            'id': uuid4(),
            'name': 'Ana',
            'birthdate': date(1992, 3, 15),
            'height': 1_67,
            'weight': 58.70,
            'sex': UserSex.FEMALE.value,
            'user_id': None
        },
        {
            'id': uuid4(),
            'name': 'Carlos',
            'birthdate': date(1985, 11, 30),
            'height': 1_72,
            'weight': 74.20,
            'sex': UserSex.MALE.value,
            'user_id': None
        }
    ]
}
