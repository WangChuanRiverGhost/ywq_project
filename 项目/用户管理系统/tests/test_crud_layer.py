# tests/test_crud_layer.py
import pytest

# ---- 下面这两行解决 crud/todo.py 里函数名被覆盖的问题 ----
# 因为 crud/todo.py 里 `db = SessionLocal()` 是模块级变量，import 时就建立连接
# conftest 里的 db_session fixture 就是为了测试时覆盖它用的

class TestUserCrudDirect:
    """直接调用 crud.user 的函数"""

    def test_create_and_get_user(self, db_session, unique_str):
        from schemas.user import UserInDB
        from crud.user import create_User, get_user_by_username

        username = f"crud_u_{unique_str}"
        user_in = UserInDB(
            username=username,
            hashed_password="fakehash",
            email=f"{username}@test.com"
        )
        created = create_User(user=user_in, db=db_session)
        assert created.id is not None
        assert created.username == username

        # 用同一个 session 查回来
        got = get_user_by_username(username, db=db_session)
        assert got is not None
        assert got.email == f"{username}@test.com"

class TestTodoCrudDirect:
    """直接调用 crud.todo 的函数"""

    def test_full_crud_flow(self, db_session, unique_str):
        from schemas.todo import ToDoInDB, ToDoUPdate
        from crud.todo import (
            create_Todo, get_all_todos, get_todo_by_id,
            update_Todo, del_todo
        )

        # 增
        title = f"crud_todo_{unique_str}"
        t = create_Todo(
            todo=ToDoInDB(title=title, status="未完成"),
            db=db_session
        )
        assert t.id is not None

        # 查全部（应该至少 1 条）
        all_todos = get_all_todos(db=db_session)
        assert any(item.id == t.id for item in all_todos)

        # 按 id 查
        got = get_todo_by_id(select_id=t.id, db=db_session)
        assert got is not None
        assert got.title == title

        # 改
        updated = update_Todo(
            update_todo=ToDoUPdate(todo_id=t.id, title=title+"_改", status="已完成"),
            db=db_session
        )
        assert updated.title == title+"_改"

        # 删
        deleted = del_todo(del_id=t.id, db=db_session)
        assert deleted is not None
        # 再查应该 None
        assert get_todo_by_id(select_id=t.id, db=db_session) is None