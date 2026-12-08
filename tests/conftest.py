import pytest 
from app import create_app 
from app.config import TestConfig 
from app.extensions import db 

# A fixture is prepared test setup that pytest builds and hands to your test. 

@pytest.fixture 
def app(): 
    application = create_app(TestConfig) 
    yield application 
    
    with application.app_context(): 
        db.session.remove() 
        db.drop_all() 
        db.engine.dispose()
        
@pytest.fixture 
def client(app): 
    return app.test_client() 

@pytest.fixture 
def auth_headers(client): 
    return register_and_login(client) 

def register_and_login(client, *, email="asha@example.com", password="Str0ngPass!99x"): 
    """Helper (not a fixture): register → login → Authorization headers.""" 
    client.post("/auth/register", json={"email": email, "password": password}) 
    res = client.post("/auth/login", json={"email": email, "password": password}) 
    token = res.get_json()["access_token"] 
    return {"Authorization": f"Bearer {token}"}