from models.user import User  # 导入表模型
import pytest

'''注册功能测试'''
def test_registeruser(client,db):  # 正常：注册用户

    resp = client.post("/users/register", json={"username": '张三',"password": 'qwe123!@#'})  # 发送请求，返回响应体

    assert resp.status_code == 200  # 第一层校验：状态码
    data = resp.json()
    assert 'id' in data  # 第二层校验：返回给前端的字段
    assert 'username' in data
    assert isinstance(data['id'],int)  # 第三层校验：数据类型
    assert isinstance(data['username'],str)
    user = db.query(User).filter(User.username=='张三').first()
    assert user is not None  # 第四层校验：验证数据是否入库

def test_registeruser_repeat(client):  # 异常：重复注册用户，返回400

    resp = client.post("/users/register", json={"username": '张三',"password": 'qwe123!@#'})  # 发送请求，返回响应体

    assert resp.status_code == 400

@pytest.mark.parametrize('username,password',[
    ('','qqqqpi!23'),  # 异常：用户名为空
    ('王五','qqq'),  # 异常：密码过短
    ('赵六','qqqqqqqqqqqqqqqqqqqqqqqqqqq'),  # 异常：密码过长
])
def test_registerUser(client,db,username,password):  # 异常：用户输入异常，返回422
    
    resp = client.post("/users/register", json={"username": username,"password": password})  # 发送请求，返回响应体

    assert resp.status_code == 422

'''登录功能测试'''
def test_userlogin(client):  # 正常：登录，用token验证通过并返回id
    resp = client.post('/users/login',json={"username": '张三',"password": 'qwe123!@#'})
    
    assert resp.status_code == 200  # 第一层校验：状态码
    data = resp.json()
    assert 'message' in data  # 第二层校验：返回给前端的字段
    assert 'username' in data
    assert 'access_token' in data
    assert 'token_type' in data  

    assert isinstance(data['message'],str)  # 第三层校验：数据类型
    assert isinstance(data['username'],str)
    assert isinstance(data['access_token'],str)
    assert isinstance(data['token_type'],str)

    token = data['access_token']  # 第四层校验：验证token是否正确并返回对应id
    resp_token = client.get('/users/my-account',headers={"Authorization": f"Bearer {token}"})
    assert resp_token.json()['user_id'] == 1

def test_userlogin_passworderror(client):  # 异常：登录时密码错误，返回401
    resp = client.post('/users/login',json={"username": '张三',"password": 'qqq123!@#'})
    
    assert resp.status_code == 401

def test_userlogin_noexist(client):  # 异常：登录时用户名未注册，返回404
    resp = client.post('/users/login',json={"username": '李四',"password": 'qqq123!@#'})
    
    assert resp.status_code == 404

'''token访问'''
def test_notokenvisit(client):  # 异常：不带token访问，返回401

    resp = client.get('/users/my-account')
    assert resp.status_code == 401  # 第一层校验：状态码

if __name__ == '__main__':
    pytest.main(["-v", __file__])
