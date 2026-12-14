
def test_get_docs(client):

    resp = client.get("/docs")
    assert resp.status_code == 200

def test_get_todos(client):

    resp = client.get("/todos/")
    assert resp.status_code == 200
