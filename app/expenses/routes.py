   

from flask import Blueprint, g, request, url_for   , abort
from app.errors import validation_error 
from app.extensions import db 
from app.models import Expense, User 
from app.validators import validate_expense 
from app.auth.decorators import login_required

bp = Blueprint("expenses", __name__, url_prefix="/expenses")     
DEMO_EMAIL = "demo@example.com"





@bp.get("")
@login_required
def list_expense():     
    expenses = db.session.execute(db.select(Expense).where(Expense.user_id==g.user_id).order_by(Expense.date, Expense.id)).scalars().all()     
    return {"count": len(expenses), "expenses": [e.to_dict() for e in expenses]}     

@bp.post("") 
@login_required
def create_expense():
    clean, errors = validate_expense(request.get_json(silent=True))     
    if errors:         
        return validation_error(errors)     
    expense=Expense(user_id=g.user.id, **clean)     
    db.session.add(expense)     
    db.session.commit()     
    location = url_for("expenses.get_expense", expense_id=expense.id)     
    return expense.to_dict(), 201, {"Location": location}

@bp.get("/<int:expense_id>") 
@login_required
def get_expense(expense_id):     
    return get_own_expense_or_404(expense_id).to_dict()     

@bp.put("/<int:expense_id>") 
@login_required
def update_expense(expense_id):     
    expense = get_own_expense_or_404(expense_id)     
    clean, errors = validate_expense(request.get_json(silent=True))     
    if errors:         
        return validation_error(errors)     
    for key, value in clean.items():         
        setattr(expense, key, value)     
        db.session.commit()     
        return expense.to_dict()
    
@bp.delete("/<int:expense_id>") 
@login_required
def delete_expense(expense_id):     
    expense = get_own_expense_or_404(Expense, expense_id)     
    db.session.delete(expense)     
    db.session.commit()     
    return "", 204

def get_own_expense_or_404(expense_id:int) -> Expense:
    expense=db.session.execute(
        db.select(Expense).where(Expense.id==expense_id,Expense.user_id==g.user_id)
    ).scalar_one_or_none()
    if expense is None:
        abort(404, description="Expense not found")   # also for other users' expenses: don't reveal they exist 
    return expense

