from functools import wraps 
import jwt 
from flask import abort, g, request   , current_app
from app.auth.tokens import decode_token 
from app.extensions import db 
from app.models import User   

def login_required(view):     
    @wraps(view)     
    def wrapper(*args, **kwargs):         
        header = request.headers.get("Authorization", "")         
        scheme, _, token = header.partition(" ")           
        if scheme != "Bearer" or not token:             
            abort(401, description="Missing or invalid Authorization header")      

        try:             
            user_id = decode_token(token)         
        except jwt.ExpiredSignatureError as e:             
            #current_app.logger.warning("Expired token: %r",e)
            abort(401, description="Token has expired, please log in again")         
        except (jwt.InvalidTokenError, ValueError, KeyError) as e:
            #current_app.logger.warning("Invalid token: %r",e)
            abort(401, description="Invalid token")           
            
        user = db.session.get(User, user_id)         
        if user is None:             
            abort(401, description="User not found")     

        g.user = user         
        return view(*args, **kwargs)     
    
    return wrapper