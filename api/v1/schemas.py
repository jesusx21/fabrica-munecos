create_user_schema = {
  'type': 'object',
  'properties': {
    'names': {'type': 'string'},
    'lastNames': {'type': 'string'},
    'email': {'type': 'string', 'format': 'email'},
    'password': {'type': 'string', 'minLength': 8},
    'birthdate': {'type': 'string', 'format': 'date'},
    'sex': {'type': 'string', 'enum': ['male', 'female', 'other']},
    'height': {'type': 'number'},
    'weight': {'type': 'number'},
  },
  'required': ['names', 'lastNames', 'email', 'password'],
  'additionalProperties': False
}
