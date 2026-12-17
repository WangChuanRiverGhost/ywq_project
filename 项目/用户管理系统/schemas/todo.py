from pydantic import BaseModel

class ToDoInDB(BaseModel):

    title: str
    status: str

class ToDoUPdate(ToDoInDB):

    todo_id: int