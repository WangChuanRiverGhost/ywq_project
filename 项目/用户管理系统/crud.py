from sqlalchemy.orm import sessionmaker
from models import User,Todo  # 导入表模型
from schemas.user import UserInDB  # 导入用户数据模型
from schemas.todo import ToDoInDB,ToDoUPdate  # 导入代办数据模型
from database import engine

from database import session

# User CRUD

'''增'''
def create_user(db:session,user:UserInDB):  # 创建新用户：输入一个用户模型，存入数据库
    user_db = User(user_id=user.user_id,username=user.username,hashed_password=user.hashed_password,email=user.email)
    db.add(user_db)
    db.commit()
    db.refresh(user_db)
    return user_db
    
'''查'''
def get_user_by_username(db:session,username:str):  # 根据用户输入的用户名查用户：用于注册时查重以及登录验证
    return db.query(User).filter(User.username==username).first()

# Todo CRUD

'''增'''
def create_todo(db:session,todo:ToDoInDB):  # 增加代办
    todo_db = Todo(title=todo.title,done=todo.status)
    db.add(todo_db)
    db.commit()
    db.refresh(todo_db)
    return todo_db

'''删'''
def delete_todo(db:session,del_id:int):  # 按id删除代办
    del_todo = get_todo_by_id(db=db,select_id=del_id)
    if not del_todo:
        return None
    db.delete(del_todo)
    db.commit()
    return del_todo

'''改'''
def update_todo(db:session,update_todo:ToDoUPdate):  # 修改代办：改标题/状态/都改
    todo = get_todo_by_id(db, update_todo.todo_id)
    if not todo:
        return None
    if not update_todo.title:
        todo.title = update_todo.title
    if not update_todo.status:
        todo.done = update_todo.status
    db.commit()
    db.refresh(todo)
    return todo

'''查'''
def get_all_todos(db:session):  # 查所有代办
    return db.query(Todo).all()

def get_todo_by_id(db:session,select_id:int):  # 按id查某一条代办
    return db.query(Todo).filter(Todo.id==select_id).first()

def get_todo_by_status(db:session,status:int):  # 按状态查代办列表
    if status == 1:
        return db.query(Todo).filter(Todo.done=="已完成").first()
    else:
        return db.query(Todo).filter(Todo.done=="未完成").first()

