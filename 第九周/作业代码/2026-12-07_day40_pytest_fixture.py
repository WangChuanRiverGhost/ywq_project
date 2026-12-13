import pytest
# 测试用例
def test_a():
    assert 3 > 2
    assert 'a' != 'a'
    assert [0,1,2] is not None

# fixture
@pytest.fixture
def list_fixture():
    l = []  # 创建列表
    yield l  # 返回列表
    l.clear()  # 清空列表
    print(l)

def test_f(list_fixture):
    list_fixture.append(0)
    print(list(list_fixture))
    assert 3 < 2


if __name__ == "__main__":
    
    pytest.main(["-s", __file__])