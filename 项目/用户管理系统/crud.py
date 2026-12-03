from models import User,Todo  # 导入表模型
from schemas.user import UserInDB  # 导入用户数据模型
from schemas.todo import ToDoInDB,ToDoUPdate  # 导入代办数据模型

from database import SessionLocal

db = SessionLocal()
# User CRUD
'''增'''
def create_User(user:UserInDB,db=db):  # 创建新用户：输入一个用户模型，存入数据库
    user_db = User(username=user.username,hashed_password=user.hashed_password,email=user.email)
    db.add(user_db)
    db.commit()
    db.refresh(user_db)
    return user_db
    
'''查'''
def get_user_by_username(username:str,db=db):  # 根据用户输入的用户名查用户：用于注册时查重以及登录验证
    return db.query(User).filter(User.username==username).first()

# Todo CRUD

'''增'''
def create_Todo(todo:ToDoInDB,db=db):  # 增加代办
    todo_db = Todo(title=todo.title,done=todo.status)
    db.add(todo_db)
    db.commit()
    db.refresh(todo_db)
    return todo_db

'''删'''
def del_todo(del_id:int,db=db):  # 按id删除代办
    del_todo = get_todo_by_id(db=db,select_id=del_id)
    if not del_todo:
        return None
    db.delete(del_todo)
    db.commit()
    return del_todo

'''改'''
def update_Todo(update_todo:ToDoUPdate,db=db):  # 修改代办：改标题/状态/都改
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
def get_all_todos(db=db):  # 查所有代办
    return db.query(Todo).all()

def get_todo_by_id(select_id:int,db=db):  # 按id查某一条代办
    return db.query(Todo).filter(Todo.id==select_id).first()

def get_todo_by_status(status:int,db=db):  # 按状态查代办列表
    if status == 1:
        return db.query(Todo).filter(Todo.done=="已完成").all()
    else:
        return db.query(Todo).filter(Todo.done=="未完成").all()

