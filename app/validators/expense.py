import datetime as dt
from decimal import Decimal , ROUND_HALF_UP

MAX_AMOUNT=Decimal("10000000")

def validate_expense(data) -> tuple[dict,dict]:
    if not isinstance(data,dict):
        return {},{"body":"Request body must be a JSON object"}
    clean,errors={},{}

    #Validate date
    raw_date=data.get("date")
    try:
        clean["date"]=dt.datetime.strptime(str(raw_date),"%Y-%m-%d").date()
    except(TypeError,ValueError):
        errors["date"]="Date must be valid date in YYYY-MM-DD format"

    #Validate category
    category=data.get("category")
    if not isinstance(category,str) or not category.strip():
        errors["category"] = "Category must be a non-empty string"    
    elif len(category.strip()) > 50:         
        errors["category"] = "Category must be at most 50 characters long"     
    else:         
        clean["category"] = category.strip()       
    
    # Amount
    raw_amount = data.get("amount")
 
    if(isinstance(raw_amount, bool) or not isinstance(raw_amount, (int, float, Decimal))):
        errors["amount"] = "Amount must be a number"
    elif not 0 <= Decimal(str(raw_amount)) <= MAX_AMOUNT:
        errors["amount"] = f"Amount must be between 0 and {MAX_AMOUNT}"
    else:
        clean["amount"] = Decimal(str(raw_amount)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
 
    # Note
    note = data.get("note")
    if not isinstance(note, str) or not note.strip():
        errors["note"] = "Note must be a non-empty string"
    elif len(note.strip()) > 200:
        errors["note"] = "Note must be at most 200 characters long"
    else:
        clean["note"] = note.strip()
 
    return clean, errors
