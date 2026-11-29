from fastapi import APIRouter,Depends, HTTPException
from database import session
from crud import get_all_todos, get_todo_by_id,get_todo_by_status, create_Todo, update_Todo, del_todo

from schemas.todo import ToDoInDB, ToDoUPdate  # 导入todo的pydantic模型（用于用户输入检测）


router = APIRouter(prefix="/todos", tags=["待办"])

def get_db():
    db = session
    try:
        yield db
    finally:
        db.close()

"""增加代办"""
@router.post("/create-todo")  # 新增代办
def create_todo(todo: ToDoInDB,db:session=Depends(get_db)):
    todo = create_Todo(db=db,todo=todo)
    return {"message": f"代办已添加 标题：{todo.title}"}

"""查询代办"""
@router.get("")  # 查询所有任务
def get_todo(db:session=Depends(get_db)):
    rows = get_all_todos(db=db)
    return {"message": rows}

@router.get("/check-todoid")  # 查询指定id任务
def get_todo(id:int,db:session=Depends(get_db)):
    rows = get_todo_by_id(db=db,select_id=id)
    return {"message": rows}

@router.get("/check-todo/not-finished")  # 查询未完成任务
def get_not_finished_todo(db:session=Depends(get_db)):
    rows = get_todo_by_status(db=db,status=0)
    return {"message": rows}

@router.get("/check-todo/finished")  # 查询已完成任务
def get_finished_todo(db:session=Depends(get_db)):
    rows = get_todo_by_status(db=db,status=1)
    return {"message": rows}

"""修改代办"""
@router.put("/edit-todo/{todo_id}")  # 修改代办状态
def update_todo(update_todo:ToDoUPdate,db:session=Depends(get_db)):
    update_Todo(db=db,update_todo=update_todo)
    return {"message": "状态修改完成"}

"""删除代办"""
@router.delete("/delete-todo/{todo_id}")  # 删除代办
def delete_todo(todo_id: int,db:session=Depends(get_db)):
    del_todo(db=db,del_id=todo_id)
    return {"message": "代办已删除"}