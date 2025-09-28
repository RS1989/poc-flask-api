from pydantic import BaseModel, Field, ConfigDict

class User(BaseModel):
    user_name: str = Field(..., min_length=2, max_length=100, alias="username")

class UserCreate(User):
    password: str = Field(..., min_length=3, max_length=128)

class UserRead(User):
    id: int
    model_config = ConfigDict(from_attributes=True)