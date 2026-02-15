from pydantic import BaseModel
from typing import Optional
from ..models.user import UserRole


class Token(BaseModel):
    """Schema for JWT token response."""
    access_token: str
    token_type: str = "bearer"
    role: UserRole


class TokenData(BaseModel):
    """Schema for token payload data."""
    email: Optional[str] = None
    role: Optional[UserRole] = None
