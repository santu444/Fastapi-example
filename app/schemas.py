from typing import Annotated
from pydantic import BaseModel, ConfigDict, EmailStr, Field
from datetime import datetime


class PostBase(BaseModel):
    title: str
    content: str
    published: bool = True


class PostCreate(PostBase):
    pass


class Userout(BaseModel):
    id: int
    email: EmailStr
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class Post(PostBase):
    id: int
    created_at: datetime
    owner_id: int
    owner: Userout

    model_config = ConfigDict(from_attributes=True)


class Postout(BaseModel):
    Post: Post
    votes: int

    model_config = ConfigDict(from_attributes=True)


class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(..., min_length=6, max_length=50)


class Userlogin(BaseModel):
    email: EmailStr
    password: str = Field(..., min_length=6, max_length=50)


class TokenData(BaseModel):
    id: int | None = None


class Token(BaseModel):
    access_token: str
    token_type: str


class vote(BaseModel):
    post_id: int
    dir: Annotated[int, Field(le=1)]