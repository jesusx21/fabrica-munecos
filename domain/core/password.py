import hashlib
import secrets


class Password:
    def __init__(self, hash: str = None, salt: str = None):
        self.hash = hash
        self.salt = salt

    @staticmethod
    def encode(raw_password: str):
        password_salt = secrets.token_hex(32)
        password = Password(salt=password_salt)
        password.hash = password.hash_password(raw_password)

        return password

    def verify(self, password: str):
        return self.hash == self.hash_password(password)

    def hash_password(self, password: str):
        return hashlib.sha256(
            f'{password}{self.salt}'.encode()
        ).hexdigest()
