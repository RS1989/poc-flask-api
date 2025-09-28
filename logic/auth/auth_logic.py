from repository.user_repository import UserRepository
from schema.auth.auth import LoginRequest, TokenResponse, VerifyResponse, ErrorResponse

class InvalidCredentialsError(Exception):
    pass

class AuthLogic:
    def __init__(self, user_repository: UserRepository, token_provider):
        self.user_repository = user_repository
        self.token_provider = token_provider

    def authenticate(self, login: LoginRequest) -> TokenResponse | ErrorResponse:
        user = self.user_repository.get_user_by_username(login.username)
        if not user or user.password_plain != login.password:
            raise InvalidCredentialsError

        token = self.token_provider.create_token(login.username)
        return TokenResponse(access_token=token)

    def verify_identity(self, identity: str) -> VerifyResponse:
        return VerifyResponse(authenticated=True, user=identity)