import pytest
from models.todo import Todo
'''创建功能测试'''
@pytest.mark.parametrize('title,status',[
    ('起床','未完成'),
    ('刷牙','未完成'),
    ('吃饭','未完成'),
    ('上课','未完成'),
    ('写作业','未完成'),
    ('拿快递','未完成'),
    ('洗澡','未完成'),
])
def test_createtodos(client,db,title,status):

    resp = client.post('/todos/create-todo',json={'title':title,'status':status})

    assert resp.status_code == 200

    data = resp.json()
    assert 'message' in data
    assert isinstance(data['message'],str)

    todos = db.query(Todo).all()  # 查询数据全部入库
    assert len(todos) == 7

'''删除功能测试'''
@pytest.mark.parametrize('todo_id',[3,1])
def test_deltodo_exist(client,db,todo_id):
    
    resp = client.delete(f'/todos/delete-todo/{todo_id}')

    assert resp.status_code == 200

    assert resp.json == {"message": "代办已删除"}

    

'''查询功能测试'''
def test_alltodos(client):  # 所有代办

    resp = client.get("/todos")
    assert resp.status_code == 200

    data = resp.json()
    assert 'message' in data
    assert isinstance(data['message'],str)


