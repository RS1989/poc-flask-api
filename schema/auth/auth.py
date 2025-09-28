from pydantic import BaseModel

class LoginRequest(BaseModel):
    username: str
    password: str

class TokenResponse(BaseModel):
    access_token: str

class VerifyResponse(BaseModel):
    authenticated: bool
    user: str

class ErrorResponse(BaseModel):
    error: str