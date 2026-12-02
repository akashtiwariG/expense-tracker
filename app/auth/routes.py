from flask import Blueprint     

bp = Blueprint("auth", __name__, url_prefix="/auth")   

# @bp.route("/register", methods=["POST"]) 
@bp.post("/register") 
def register():
    #TODO: Implement the register logic     
    return {"message": "Register endpoint"}    

# @bp.route("/login", methods=["POST"])
@bp.post("/login")
def login():   
   #TODO: Implement the login logic   
   return {"message": "Login endpoint"}