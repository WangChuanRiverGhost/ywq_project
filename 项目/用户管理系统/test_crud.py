from re import S
from database import session
from crud import *
from schemas.user import UserInDB

db = session
user = UserInDB(user_id=100001,username="test_user", hashed_password="hashed_pwd", email="test@test.com")
# 增
u = create_user(db, user=user)
print(f"✅ 创建用户成功！id={u.id}, username={u.username}")

# 查
got = get_user_by_username(db, "test_user")
print(f"✅ 查到用户：id={got.id}")

# 新增 todo
t = create_todo(db, "写测试用例", done=False)
print(f"✅ 新增 todo：id={t.id}, title={t.title}")

# 查所有
all_todos = get_all_todos(db)
print(f"✅ 查所有 todo：共 {len(all_todos)} 条")

# 修改
updated = update_todo(db, t.id, done=True)
print(f"✅ 修改 todo：done={updated.done}")

# 删除
deleted = delete_todo(db, t.id)
print(f"✅ 删除 todo：id={deleted.id}")

db.close()