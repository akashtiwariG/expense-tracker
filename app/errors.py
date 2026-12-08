from http.client import HTTPException
from flask import current_app


def validation_error(errors:dict):
    return {"error":"Validation error","details":errors},400



def register_error_handler(app):
    @app.errorhandler(HTTPException)
    def handle_http_error(e):
         return {"error": e.name,  "message": e.description}, e.code 
    
    @app.errorhandler(Exception)
    def handle_unexpected_error(e):
         current_app.logger.exception("Unhandled Error %r", e) 
         return {"error": "Inetrnal Server Error",  "message": "Something went wrong, Please try again later"}, 500