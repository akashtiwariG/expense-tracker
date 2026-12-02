from flask import Blueprint     

bp = Blueprint("expenses", __name__, url_prefix="/expenses")     

@bp.get("") 
def list_expense():     
    return {"count": 0, "expenses": []}  