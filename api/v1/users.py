from datetime import date
from decimal import Decimal

from falcon import Request, Response, HTTP_CREATED
from falcon.media.validators import jsonschema

from .schemas import create_user_schema
from api.errors import HTTPBadRequest, HTTPConflict, HTTPInternalServerError
from database.stores.types import Database
from domain.create_user import CreateUser
from domain.entities.types import UserSex
from domain.errors import EmailAlreadyRegistered


class UsersResource:
    def __init__(self, database: Database):
        self.database = database

    @jsonschema.validate(create_user_schema)
    async def on_post(self, req: Request, resp: Response):
        data = await req.media

        birthdate = None

        if 'birthdate' in data:
            try:
                birthdate = date.fromisoformat(data['birthdate'])
            except ValueError as error:
                raise HTTPBadRequest(code='INVALID_BIRTHDATE') from error

        weight = None

        if 'weight' in data:
            try:
                weight = Decimal(str(data['weight']))
            except Exception as error:
                raise HTTPBadRequest(code='INVALID_WEIGHT') from error

        create_user = CreateUser(
            self.database,
            data['email'].strip(),
            data['password'],
            data['names'].strip(),
            data['lastNames'].strip(),
            birthdate,
            UserSex(data['sex'].strip()) if 'sex' in data else None,
            data.get('height'),
            weight
        )

        try:
            user, profile = await create_user.execute()
        except EmailAlreadyRegistered:
            raise HTTPConflict(code='EMAIL_ALREADY_USED')
        except Exception as error:
            raise HTTPInternalServerError(code='SERVER_ERROR') from error

        resp.status = HTTP_CREATED
        resp.media = self._format_user(user, profile)

    def _format_user(self, user, profile):
        return {
            'id': str(user.id),
            'birthdate': str(profile.birthdate) if profile.birthdate else None,
            'email': user.email,
            'height': float(profile.height) if profile.height is not None else None,
            'name': profile.name,
            'sex': profile.sex.value if profile.sex else None,
            'weight': profile.weight,
            'createdAt': str(user.created_at),
            'updatedAt': str(user.updated_at)
        }
