from typing import Optional
from pydantic import BaseModel, EmailStr
from pydantic.types import conint
from datetime import datetime





class UserCreate(BaseModel):
    email: EmailStr
    password: str

class UserOut(BaseModel):
    id: int
    email: EmailStr
    created_at: datetime

    model_config = {"from_attributes": True}

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    id: Optional[int]


# schema/pydantic models define the structure of a request & response

class PostBase(BaseModel):
    title: str
    content: str
    published: bool = True

class PostCreate(PostBase):
    pass

class PostUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    published: Optional[bool] = True

class Post(BaseModel):
    id: int
    owner_id: int
    title: str
    content: str
    published: bool
    created_at: datetime
    owner: UserOut
    model_config = {"from_attributes": True}

class PostOut(BaseModel):
    Post:Post
    votes: int

class Vote(BaseModel):
    post_id: int
    vote_dir: conint(le=1) # type: ignore