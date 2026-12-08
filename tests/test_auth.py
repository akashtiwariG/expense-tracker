from tests.conftest import register_and_login 

# Strong enough for zxcvbn (register uses check_strength=True; score >= 3) 
PASSWORD = "Str0ngPass!99x" 
# Integration Testing 

def test_health(client): 
    data = client.get("/health").get_json() 
    assert data["status"] == "ok" 
    assert data["database"] == "ok" 
    assert "sqlite_version" in data 
    
def test_register_success(client): 
    res = client.post("/auth/register", json={"email": "Asha@Example.com", "password": PASSWORD}) 
    assert res.status_code == 201 # email-validator: domain lowercased; local-part case usually kept assert res.get_json()["email"] == "Asha@example.com" assert "password" not in res.get_json() and "password_hash" not in res.get_json()