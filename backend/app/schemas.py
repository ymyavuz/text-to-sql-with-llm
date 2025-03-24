from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class UserBase(BaseModel):
    username: str
    email: Optional[str] = None

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: int
    
    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str
    user: User

class TokenData(BaseModel):
    username: Optional[str] = None

class QueryBase(BaseModel):
    natural_language: str

class QueryCreate(QueryBase):
    pass

class Query(QueryBase):
    id: int
    sql_query: str
    result: Optional[str] = None
    created_at: datetime
    user_id: int

    class Config:
        from_attributes = True

class QueryResponse(Query):
    pass 