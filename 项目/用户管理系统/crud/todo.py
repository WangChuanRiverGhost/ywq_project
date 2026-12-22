from models import User,Todo  # 导入表模型
from schemas.user import UserInDB  # 导入用户数据模型
from schemas.todo import ToDoInDB,ToDoUPdate  # 导入代办数据模型
from sqlalchemy.orm import Session
from fastapi import HTTPException, status

# Todo CRUD

'''增'''
def create_Todo(todo:ToDoInDB,db=Session):  # 增加代办
    todo_db = Todo(title=todo.title,done=todo.status)
    db.add(todo_db)
    db.commit()
    db.refresh(todo_db)
    return todo_db

'''删'''
def del_todo(del_id:int,db=Session):  # 按id删除代办
    del_todo = get_todo_by_id(db=db,select_id=del_id)
    if not del_todo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"ID {del_id} 的待办事项不存在",
        )
    db.delete(del_todo)
    db.commit()
    return del_todo

'''改'''
def update_Todo(update_todo:ToDoUPdate,db=Session):  # 修改代办：改标题/状态/都改
    todo = get_todo_by_id(select_id=update_todo.todo_id, db=db)
    if not todo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"ID {update_todo.todo_id} 的待办事项不存在",
        )
    if update_todo.title:
        todo.title = update_todo.title
    if update_todo.status:
        todo.done = update_todo.status
    db.commit()
    db.refresh(todo)
    return todo

'''查'''
def get_all_todos(db=Session):  # 查所有代办
    return db.query(Todo).all()

def get_todo_by_id(select_id:int,db=Session):  # 按id查某一条代办
    data = db.query(Todo).filter(Todo.id==select_id).first()
    if not data:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"ID {select_id} 的待办事项不存在",
        ) 
    else:
        return data
def get_todo_by_status(status:int,db=Session):  # 按状态查代办列表
    if status == 1:
        return db.query(Todo).filter(Todo.done=="已完成").all()
    else:
        return db.query(Todo).filter(Todo.done=="未完成").all()

