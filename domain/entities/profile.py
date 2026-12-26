from datetime import date, datetime, timezone
from decimal import Decimal
from uuid import UUID

from dateutil import relativedelta

from .types import UserSex
from domain.core import Entity


class Profile(Entity):
    def __init__(
        self,
        name: str,
        sex: UserSex,
        birthdate: date,
        id: UUID = None,
        height: int = None,
        weight: Decimal = None,
        user_id: UUID = None,
        created_at: datetime = None,
        updated_at: datetime = None
    ):
        super().__init__(id, created_at, updated_at)

        self.name = name
        self.sex = sex
        self.birthdate = birthdate
        self.height = height
        self.weight = weight
        self.user_id = user_id

    @property
    def age(self):
        today = datetime.now(timezone.utc).date()
        age = relativedelta.relativedelta(today, self.birthdate)

        return age.years
