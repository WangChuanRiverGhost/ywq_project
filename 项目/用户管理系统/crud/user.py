from models import User,Todo  # 导入表模型
from schemas.user import UserInDB  # 导入用户数据模型
from schemas.todo import ToDoInDB,ToDoUPdate  # 导入代办数据模型

from database import SessionLocal

# User CRUD
'''增'''
def create_User(user:UserInDB,db=None):  # 创建新用户：输入一个用户模型，存入数据库
    own = db is None
    if own:
        db = SessionLocal()
    try:
        user_db = User(username=user.username,hashed_password=user.hashed_password,email=user.email)
        db.add(user_db)
        db.commit()
        db.refresh(user_db)
        return user_db
    finally:
        if own:
            db.close()

'''查'''
def get_user_by_username(username:str,db=None):  # 根据用户输入的用户名查用户：用于注册时查重以及登录验证
    own = db is None
    if own:
        db = SessionLocal()
    try:
        return db.query(User).filter(User.username==username).first()
    finally:
        if own:
            db.close()
