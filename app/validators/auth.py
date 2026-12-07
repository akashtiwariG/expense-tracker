from email_validator import validate_email, EmailNotValidError 
from zxcvbn import zxcvbn 
import requests  
 
MIN_PASSWORD_LEN = 8 
MAX_PASSWORD_LEN = 72  # bcrypt-friendly; hash column (String(255)) stores the hash, not this MIN_STRENGTH_SCORE = 3  # zx  
MIN_STRENGTH_SCORE = 1
def validate_credentials(data, *, check_strength: bool = False) -> tuple[dict, dict]:       
    if not isinstance(data, dict):         
        raise ValueError("data must be a dict")       
    clean, errors = {}, {}       
    
    # Validate email     
    email = data.get("email")
    #EMAIL_RE.match(email.strip())     
    if not isinstance(email, str) or not email.strip():         
        errors["email"] = "Email must be a valid string"     
    else:         
        try:             
            result = validate_email(email.strip(), check_deliverability=False)             
            clean["email"] = result.normalized        
        except EmailNotValidError as e:             
            # errors["email"] = str(e)                 
            errors["email"] = "Email must be a valid"

    #Validate password
    password = data.get("password")     
    if not isinstance(password, str):         
        errors["password"] = "Password must be a string"     
    elif not MIN_PASSWORD_LEN <= len(password) <= MAX_PASSWORD_LEN:         
        errors["password"] = f"Password must be between {MIN_PASSWORD_LEN} and {MAX_PASSWORD_LEN} characters long"       
    elif check_strength:         
        # zxcvbn(password)         
        strength = zxcvbn(password, user_inputs=[clean.get("email", "")])         
        if strength["score"] < MIN_STRENGTH_SCORE:             
            warning = (strength.get("feedback") or {}).get("warning") or "password is too weak"             
            suggestions = (strength.get("feedback") or {}).get("suggestions") or []             
            hint = "; ".join(s for s in suggestions if s)             
            errors["password"] = f"{warning}" + (f" ({hint})" if hint else "")         
        else:             
            clean["password"] = password    
    else:         
        clean["password"] = password       
        
    return clean, errors
    