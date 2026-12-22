from typing import Optional
from pydantic import BaseModel

class ToDoInDB(BaseModel):

    title: str
    status: str

class ToDoUPdate(ToDoInDB):
    todo_id: Optional[int] = None
    title: Optional[str] = None
    status: Optional[str] = None