import pytest
from models.todo import Todo

'''添加数据之前-查空表'''
def test_checktodos_nodata(client):  # 边界：在todos没有数据时查空表，返回200，空列表
    resp = client.get('/todos')
    assert resp.status_code == 200
    data = resp.json()
    assert 'message' in data
    assert isinstance(data['message'],str)
    assert data['message'] == []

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
def test_createtodo(client,title,status):  # 正常：添加七条数据，返回200

    resp = client.post('/todos/create-todo',json={'title':title,'status':status})

    assert resp.status_code == 200

    data = resp.json()
    assert 'message' in data
    assert isinstance(data['message'],str)

def test_todos_total(db):  # 添加数据后查到七条数据

    assert db.query(Todo).count() == 7

'''删除功能测试'''
def test_deltodo_exist(client,db):  # 正常：删除第三条数据，返回200，已删除，查到六条数据，且id为3的数据不在查到的数据中
    
    resp = client.delete(f'/todos/delete-todo/{3}')

    assert resp.status_code == 200
    
    assert resp.json() == {"message": "代办已删除"}

    todos = db.query(Todo).all()  # 查询数据数量
    assert len(todos) == 6  # 总数据为6条
    for todo in todos:    
        assert todo['id'] != 3

def test_deltodo_border(client,db):  # 边界：删除第一条数据，返回200，已删除，查到五条数据，且id为1的数据不在查到的数据中

    resp = client.delete(f'/todos/delete-todo/{1}')

    assert resp.status_code == 200
    
    assert resp.json() == {"message": "代办已删除"}

    todos = db.query(Todo).all()  # 查询数据数量
    assert len(todos) == 5  # 总数据为6条
    for todo in todos:    
        assert todo['id'] != 1

def test_deltodo_not_exist(client):  # 异常：删除第十条数据（不存在的数据），返回404
    
    resp = client.delete(f'/todos/delete-todo/{10}')

    assert resp.status_code == 404

'''修改功能测试'''
@pytest.mark.parametrize('todo_id',[2,4,7])
def test_edittodo_status_done(client,db,todo_id):  # 正常：修改代办状态，返回200，查询id2、4、7的已完成数据条数为3
    
    resp = client.put(f'/todos/edit-todo/{todo_id}',json={'todo_id':todo_id,'status':'已完成'})

    assert resp.status_code == 200

    assert resp.json() == {"message": "修改完成"}

    for i in (2,4,7):
        todos = db.query(Todo).filter(Todo.done=="已完成" and Todo.id==i)  # 查询数据
    assert len(todos) == 3

def test_edittodo_title(client,db):  # 正常：修改代办标题，返回200，查询id2的数据标题为洗脸

    resp = client.put(f'/todos/edit-todo/{2}',json={'todo_id':2,'title':'洗脸'})

    assert resp.status_code == 200

    assert resp.json() == {'message':'修改完成'}

    todo = db.query(Todo).filter(Todo.id==2).first()  # 查找修改的数据
    assert todo['title'] == '洗脸'

def test_edittodo_titleadone(client,db):  # 正常：修改代办标题和状态，返回200，查询id2的数据标题为梳头，状态为未完成

    resp = client.put(f'/todos/edit-todo/{2}',json={'todo_id':2,'title':'梳头','status':'未完成'})

    assert resp.status_code == 200

    assert resp.json() == {'message':'修改完成'}

    todo = db.query(Todo).filter(Todo.id==2).first()  # 查找修改的数据
    assert todo['title'] == '梳头' and todo['done'] == '未完成'

def test_edittodo_noexist(client):  # 异常：修改不存在的数据，返回404

    resp = client.put(f'/todos/edit-todo/{8}',json={'todo_id':8,'status':'已完成'})

    assert resp.status_code == 404
    
'''查询功能测试'''
def test_checktodos_all(client):  # 正常：查询所有代办，返回200，列表。未完成3条，已完成2条数据

    resp = client.get("/todos")
    assert resp.status_code == 200

    data = resp.json()
    assert 'message' in data
    assert isinstance(data['message'],list)

    todos = data['message']
    finish = 0
    nofinish = 0
    for todo in todos:
        if todo['done'] == '已完成':
            finish += 1
        else:
            nofinish+=1
    assert finish == 2 and nofinish == 3

def test_checktodos_nofinish(client):  # 正常：查询未完成代办，返回200，列表。查到三条数据

    resp = client.get('/todos/check-todo/not-finished')

    assert resp.status_code == 200

    data = resp.json()
    assert 'message' in data
    assert isinstance(data['message'],list)

    assert len(data['message']) == 3

def test_checktodos_finish(client):  # 正常：查询已完成代办，返回200，列表。查到两条数据
    resp = client.get('/todos/check-todo/finished')

    assert resp.status_code == 200

    data = resp.json()
    assert 'message' in data
    assert isinstance(data['message'],list)

    assert len(data['message']) == 2

def test_checktodos_id(client):  # 正常：查询id为2的代办数据，返回200，字典，代办名称为梳头
    resp = client.get('/todos/check-todoid',json={'id':2})

    assert resp.status_code == 200

    data = resp.json()
    assert 'message' in data
    assert isinstance(data['message'],dict)

    assert data['message']['title'] == '梳头'

def test_checktodos_noexistid(client):  # 异常：查询id为10的代办数据（不存在的id），返回404
    resp = client.get('/todos/check-todoid',json={'id':10})

    assert resp.status_code == 404

def test_checktodos_nonumid(client):  # 异常：查询单条数据传入非数字，返回422
    resp = client.get('/todos/check-todoid',json={'id':'hello'})

    assert resp.status_code == 404



