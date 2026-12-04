   

from flask import Blueprint, g, request, url_for   
from app.errors import validation_error 
from app.extensions import db 
from app.models import Expense, User 
from app.validators import validate_expenses     

bp = Blueprint("expenses", __name__, url_prefix="/expenses")     
DEMO_EMAIL = "demo@example.com"

@bp.get("") 
def list_expense():     
    return {"count": 0, "expenses": []}  

@bp.before_request 
def use_demo_user():    
    user = db.session.execute(db.select(User).filter_by(email=DEMO_EMAIL)).scalar_one_or_none()     
    if user is None:         
        user = User(email=DEMO_EMAIL, password="demo_password")         
        db.session.add(user) 
    g.user=user

@bp.get("") 
def list_expense():     
    expenses = db.session.execute(db.select(Expense).order_by(Expense.date, Expense.id)).scalars().all()     
    return {"count": len(expenses), "expenses": [e.to_dict() for e in expenses]}     

@bp.post("") 
def create_expense():
    clean, errors = validate_expenses(request.get_json(silent=True))     
    if errors:         
        return validation_error(errors)     
    expense=Expense(user_id=g.user.id, **clean)     
    db.session.add(expense)     
    db.session.commit()     
    location = url_for("expenses.get_expense", expense_id=expense.id)     
    return expense.to_dict(), 201, {"Location": location}

@bp.get("/<int:expense_id>") 
def get_expense(expense_id):     
    return db.get_or_404(Expense, expense_id).to_dict()     

@bp.put("/<int:expense_id>") 
def update_expense(expense_id):     
    expense = db.get_or_404(Expense, expense_id)     
    clean, errors = validate_expenses(request.get_json(silent=True))     
    if errors:         
        return validation_error(errors)     
    for key, value in clean.items():         
        setattr(expense, key, value)     
        db.session.commit()     
        return expense.to_dict()
    
@bp.delete("/<int:expense_id>") 
def delete_expense(expense_id):     
    expense = db.get_or_404(Expense, expense_id)     
    db.session.delete(expense)     
    db.session.commit()     
    return "", 204