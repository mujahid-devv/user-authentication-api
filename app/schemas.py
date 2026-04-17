"""
Pydantic schemas for request validation and response serialization.
"""

from pydantic import BaseModel, EmailStr


# Request schemas 


class UserRegisterRequest(BaseModel):

    email: EmailStr
    password: str


class UserLoginRequest(BaseModel):

    email: EmailStr
    password: str


#  Response schemas 


class UserResponse(BaseModel):

    id: str
    email: EmailStr


class TokenResponse(BaseModel):

    access_token: str
    token_type: str = "bearer"
