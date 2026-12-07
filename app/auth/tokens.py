import datetime as dt   
import jwt 
from flask import current_app   

ALGORITHM = "HS256"  
def create_token(user_id: int)-> str:     
    """Create a JWT token for the given user ID."""     
    now = dt.datetime.now(dt.UTC)     
    payload = { "sub": str(user_id),         
            "iat": now,    
            "exp": now + dt.timedelta(minutes=current_app.config["JWT_EXPIRES_MINUTES"])  # Token expires in 7 days     
            }     
    return jwt.encode(payload, current_app.config["SECRET_KEY"], algorithm=ALGORITHM)

def decode_token(token: str) -> int:     
    """Decode a JWT token and return the user ID."""     
    payload = jwt.decode(token, current_app.config["SECRET_KEY"], algorithms=[ALGORITHM])     
    return int(payload["sub"])