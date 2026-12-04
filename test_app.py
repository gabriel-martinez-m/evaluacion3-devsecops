from app import app

def test_home_status():
    client = app.test_client()
    response = client.get('/?input=hola')
    assert response.status_code == 200
    assert b'hola' in response.data
