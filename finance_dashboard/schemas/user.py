from pydantic import BaseModel
from models.user import Role, Status

class UserCreate(BaseModel):
    name: str
    email: str
    password: str
    role: Role
    status: Status