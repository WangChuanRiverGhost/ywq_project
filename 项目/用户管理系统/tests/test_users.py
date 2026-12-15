from models.user import User  # 导入表模型
import pytest

@pytest.mark.parametrize('username,password',[
    ('张三','qwe123!@#'),  # 正常
    ('张三','qqwwe12!$%'),  # 异常：重复注册同一用户名
    ('','qqqqpi!23'),  # 异常：用户名为空
    ('王五','qqq'),  # 异常：密码过短
    ('赵六','qqqqqqqqqqqqqqqqqqqqqqqqqqq'),  # 异常：密码过长
])
def test_registerUser(client,db,username,password):
    
    resp = client.post("/users/register", json={"username": username,"password": password})  # 发送请求，返回响应体

    assert resp.status_code == 200  # 第一层校验：状态码
    data = resp.json()
    assert 'id' in data  # 第二层校验：返回给前端的字段
    assert 'username' in data
    assert isinstance(data['id'],int)  # 第三层校验：数据类型
    assert isinstance(data['username'],str)
    user = db.query(User).filter(User.username=='张三').first()
    assert user is not None  # 第四层校验：验证数据是否入库

@pytest.mark.parametrize('username,password',[
    ('张三','qwe123!@#'),  # 正常
    ('张三','qqqqwwwww'),  # 密码错误
    ('李四','qq1112223')   # 用户不存在 
])
def test_userlogin(client,username,password):

    resp = client.post('/users/login',json={"username": username,"password": password})
    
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

def test_notokenvisit(client):

    resp = client.get('/users/my-account')
    assert resp.status_code == 200  # 第一层校验：状态码

    data = resp.json()  # 第二层校验：返回数据
    assert 'user_id' in data

    assert isinstance(data['user_id'],str)  # 第三层校验：数据类型

if __name__ == '__main__':
    pytest.main(["-v", __file__])
