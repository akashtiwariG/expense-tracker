           
from flask import Flask   
from app.config import Config 
from app.extensions import db   

def create_app(config_class= Config) -> Flask:

    app = Flask(__name__)     
    app.config.from_object(config_class)     
    app.json.sort_keys = False       

    from app.errors import register_error_handler 
    from app.middleware import register_middelware 
    register_error_handler(app=app) 
    register_middelware(app=app)
    

    #   Initialize the database     
    _init_database(app)   
    
    #   Register the Blueprints     
    _register_blueprints(app)   
    
    _register_health(app)
    
    return app

def _init_database(app: Flask) -> None:     
    db.init_app(app)     
    from app.models import User, Expense  
    # noqa: F401       
    with app.app_context():         
        db.create_all()  
        
# Create database tables for our data models   
def _register_blueprints(app: Flask) -> None:
    from app.auth.routes import bp as auth_bp
    from app.expenses.routes import bp as expenses_bp
 
    app.register_blueprint(auth_bp)
    app.register_blueprint(expenses_bp)

def _register_health(app: Flask) -> None:
           
           from sqlalchemy import text     
             
           @app.get("/health")     
           def health():         
            try:             
                sqlite_version = db.session.execute(text("SELECT sqlite_version()")).scalar()
                app.logger.info("health db check: sqlite_version -> %s", sqlite_version)        
            except Exception:
                app.logger.exception("health db check failed")
                return {"status": "degraded", "database": "error"}, 503        
               
            return {            
                "status": "ok",
                "database": "ok",             
                "sqlite_version": sqlite_version,         
                }