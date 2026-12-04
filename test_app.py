from app import app

def test_home_status():
    client = app.test_client()
    response = client.get('/?input=hola')
    assert response.status_code == 200
    assert b'hola' in response.data

def test_xss_mitigated():
    client = app.test_client()
    response = client.get('/?input=<script>alert(1)</script>')
    assert response.status_code == 200
    assert b'<script>' not in response.data
    assert b'&lt;script&gt;' in response.data
    assert response.headers.get('X-Frame-Options') == 'DENY'
    assert response.headers.get('X-Content-Type-Options') == 'nosniff'
