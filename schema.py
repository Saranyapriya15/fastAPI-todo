from pydantic import BaseModel
from typing import Optional


# Base schema for a todo item:
class TodoBase(BaseModel):
    title: str
    description: Optional[str] = None
    completed: bool = False


# Schema used when creating a todo:
class TodoCreate(TodoBase):
    pass


# Schema used when updating a todo:
class TodoUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    completed: Optional[bool] = None


# Schema used for returning data (Response Model):
class TodoSchema(TodoBase):
    id: int

    class Config:
        from_attributes = True   # Required for SQLAlchemy compatibility
