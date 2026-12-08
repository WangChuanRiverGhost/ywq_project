# tests/test_user_auth.py
import pytest
from fastapi.testclient import TestClient

class TestUserRegister:
    """用户注册相关"""

    def test_register_success(self, client: TestClient, unique_str: str):
        """正常注册应该返回 200 并带上新用户 id"""
        username = f"alice_{unique_str}"
        r = client.post("/users/register", json={
            "username": username,
            "password": "secret123",
            "email": "a@b.com"
        })
        assert r.status_code == 200, r.text
        body = r.json()
        assert "id" in body
        assert body["username"] == username

    def test_register_password_too_short(self, client: TestClient):
        """密码长度 <8 应该 400"""
        r = client.post("/users/register", json={
            "username": "bob",
            "password": "1234567",    # 7 位
            "email": "b@c.com"
        })
        assert r.status_code == 400

    def test_register_password_too_long(self, client: TestClient):
        """密码长度 >15 应该 400"""
        r = client.post("/users/register", json={
            "username": "charlie",
            "password": "1234567890123456",  # 16 位
            "email": "c@d.com"
        })
        assert r.status_code == 400

    def test_register_duplicate_username(self, client: TestClient, unique_str: str):
        """重复用户名注册应该 400"""
        username = f"dup_{unique_str}"
        payload = {"username": username, "password": "pass12345"}
        # 第一次
        r1 = client.post("/users/register", json=payload)
        assert r1.status_code == 200
        # 第二次同样数据
        r2 = client.post("/users/register", json=payload)
        assert r2.status_code == 400
        assert "已存在" in r2.json()["detail"]

class TestUserLogin:
    """用户登录相关"""

    def test_login_success(self, client: TestClient, unique_str: str):
        """注册后立即登录，应该拿到 token"""
        username = f"loginme_{unique_str}"
        pwd = "secret12345"
        client.post("/users/register", json={
            "username": username, "password": pwd
        })
        r = client.post("/users/login", json={
            "username": username, "password": pwd
        })
        assert r.status_code == 200, r.text
        body = r.json()
        assert "access_token" in body
        assert body["token_type"] == "bearer"

    def test_login_wrong_password(self, client: TestClient, unique_str: str):
        """密码错误应该 401"""
        username = f"login2_{unique_str}"
        client.post("/users/register", json={
            "username": username, "password": "secret12345"
        })
        r = client.post("/users/login", json={
            "username": username, "password": "wrongpass1"
        })
        assert r.status_code == 401

    def test_login_nonexistent_user(self, client: TestClient):
        """不存在的用户登录应该 401"""
        r = client.post("/users/login", json={
            "username": "nobody_xyz_999", "password": "any12345"
        })
        assert r.status_code == 401

class TestUserAuth:
    """鉴权访问 /users/my-account"""

    def test_protected_route_with_token(self, client: TestClient, unique_str: str):
        """带合法 token 访问应该 200"""
        username = f"authme_{unique_str}"
        client.post("/users/register", json={
            "username": username, "password": "secret12345"
        })
        token = client.post("/users/login", json={
            "username": username, "password": "secret12345"
        }).json()["access_token"]

        r = client.get("/users/my-account", headers={
            "Authorization": f"Bearer {token}"
        })
        assert r.status_code == 200, r.text
        assert "user_id" in r.json()

    def test_protected_route_no_token(self, client: TestClient):
        """不带 token 应该 401"""
        r = client.get("/users/my-account")
        assert r.status_code == 401

    def test_protected_route_bad_token(self, client: TestClient):
        """带伪造 token 应该 401"""
        r = client.get("/users/my-account", headers={
            "Authorization": "Bearer this.is.a.fake.token"
        })
        assert r.status_code == 401