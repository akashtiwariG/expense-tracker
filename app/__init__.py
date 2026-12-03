           
from flask import Flask   
from app.config import Config 
from app.extensions import db   

def create_app(config_class= Config) -> Flask:

    app = Flask(__name__)     
    app.config.from_object(config_class)     
    app.json.sort_keys = False       

    db.init_app(app)     
    from app.models import User, Expense  # noqa: F401       
    
    with app.app_context():         
        db.create_all()  # Create database tables for our data models       
        
    #   Register the Blueprints     
    from app.auth.routes import bp as auth_bp
    from app.expenses.routes import bp as expenses_bp     
    
    app.register_blueprint(auth_bp)     
    app.register_blueprint(expenses_bp)       
    
    @app.get("/health")     
    def health():         
        return {"status": "ok"}       
    
    return app