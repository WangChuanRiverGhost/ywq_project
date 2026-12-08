# tests/test_todo_crud.py
import pytest
from fastapi.testclient import TestClient

class TestTodoCreate:
    def test_create_todo(self, client: TestClient):
        """创建一条待办应该 200 并返回标题"""
        r = client.post("/todos/create-todo", json={
            "title": "写测试用例",
            "status": "未完成"
        })
        assert r.status_code == 200, r.text
        body = r.json()
        assert "写测试用例" in body["message"]

class TestTodoRead:
    def test_get_all_todos(self, client: TestClient):
        """查所有应该 200 且 message 是列表"""
        # 先造一条
        client.post("/todos/create-todo", json={
            "title": "list_test", "status": "未完成"
        })
        r = client.get("/todos")
        assert r.status_code == 200, r.text
        assert isinstance(r.json()["message"], list)

    def test_get_todo_by_id(self, client: TestClient):
        """按 id 查"""
        # 先造一条拿到 id
        post_r = client.post("/todos/create-todo", json={
            "title": "id_lookup", "status": "未完成"
        })
        # 需要从返回里拿到真实 id；项目当前返回格式是字符串 message
        # 所以这里走直接查数据库的方式更稳
        from sqlalchemy import text
        from database import engine
        with engine.connect() as conn:
            row = conn.execute(
                text("SELECT id, title FROM todos ORDER BY id DESC LIMIT 1")
            ).fetchone()
        todo_id = row[0]

        r = client.get(f"/todos/check-todoid?id={todo_id}")
        assert r.status_code == 200, r.text
        # 返回的是对象的 __repr__（因为没有写返回模型），只要 status 对就算过

class TestTodoUpdateAndDelete:
    def test_update_and_delete(self, client: TestClient):
        """改 → 删 → 再查应该 None"""
        from sqlalchemy import text
        from database import engine

        # 造一条
        client.post("/todos/create-todo", json={
            "title": "will_be_deleted", "status": "未完成"
        })
        with engine.connect() as conn:
            row = conn.execute(
                text("SELECT id FROM todos WHERE title='will_be_deleted' ORDER BY id DESC LIMIT 1")
            ).fetchone()
        todo_id = row[0]

        # 改
        r_up = client.put(f"/todos/edit-todo/{todo_id}", json={
            "todo_id": todo_id, "title": "edited", "status": "已完成"
        })
        assert r_up.status_code == 200

        # 删
        r_del = client.delete(f"/todos/delete-todo/{todo_id}")
        assert r_del.status_code == 200

        # 删了之后再查应该返回 None 或 404（看实现）
        with engine.connect() as conn:
            row2 = conn.execute(
                text("SELECT id FROM todos WHERE id=:id"), {"id": todo_id}
            ).fetchone()
        assert row2 is None, "删除后数据库里不应该再有这条"

class TestTodoStatusFilter:
    def test_get_not_finished(self, client: TestClient):
        """查未完成列表"""
        client.post("/todos/create-todo", json={
            "title": "pending_item", "status": "未完成"
        })
        r = client.get("/todos/check-todo/not-finished")
        assert r.status_code == 200
        assert isinstance(r.json()["message"], list)

    def test_get_finished(self, client: TestClient):
        """查已完成列表"""
        r = client.get("/todos/check-todo/finished")
        assert r.status_code == 200