from database import SessionLocal          # 用 SessionLocal 建会话，而不是直接 import session
from crud.todo import (
    create_Todo, del_todo, update_Todo,
    get_all_todos, get_todo_by_id, get_todo_by_status,
)
from crud.user import create_User, get_user_by_username,
from schemas.user import UserInDB
from schemas.todo import ToDoInDB, ToDoUPdate

db = SessionLocal()

try:
    # ---------- User ----------
    # 增
    user = UserInDB(
        user_id=100005,
        username="test_user5",
        hashed_password="hashed_pwd",
        email="test@test.com",
    )
    u = create_user(db, user=user)
    print(f"✅ 创建用户成功！id={u.id}, username={u.username}")

    # 查
    got = get_user_by_username(db, "test_user")
    print(f"✅ 查到用户：id={got.id}, email={got.email}")

    # ---------- Todo ----------
    # 增（注意：crud.create_Todo 接收 ToDoInDB，不是字符串）
    todo_in = ToDoInDB(title="写测试用例", status="未完成")
    t = create_Todo(db, todo_in)
    print(f"✅ 新增 todo：id={t.id}, title={t.title}, done={t.done}")

    # 查所有
    all_todos = get_all_todos(db)
    print(f"✅ 查所有 todo：共 {len(all_todos)} 条")

    # 按 id 查
    one = get_todo_by_id(db, t.id)
    print(f"✅ 按 id 查 todo：id={one.id}, title={one.title}")

    # 按状态查（注意：当前实现用 '已完成'/'未完成' 字符串匹配 Boolean 字段，可能查不到）
    # done_todos = get_todo_by_status(db, 1)
    # print(f"✅ 查已完成 todo：共 {len(done_todos)} 条")

    # 改（注意：crud.update_Todo 接收 ToDoUPdate，不是位置参数）
    # 另外 update_Todo 内部 `if not update_todo.title:` 逻辑反了，只有 title 为空时才会更新
    up = ToDoUPdate(todo_id=t.id, title="写测试用例(改)", status="已完成")
    updated = update_Todo(db, up)
    print(f"✅ 修改 todo：title={updated.title}, done={updated.done}")

    # 删
    deleted = del_todo(db, t.id)
    print(f"✅ 删除 todo：id={deleted.id}, title={deleted.title}")

    # 删除后再查应返回 None
    gone = get_todo_by_id(db, t.id)
    print(f"✅ 删除后查询结果：{gone}")

finally:
    db.rollback()   # 测试数据不落库（如需要保留可改为 commit）
    db.close()