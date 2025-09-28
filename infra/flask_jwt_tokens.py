from flask_jwt_extended import create_access_token
from logic.auth.token_provider import TokenProvider

class FlaskJWTTokenProvider(TokenProvider):
    def create_token(self, username: str) -> str:
        return create_access_token(
            identity=username,
            additional_claims={"username": username}
        )