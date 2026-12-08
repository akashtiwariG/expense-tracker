"""Middleware: code that runs before and after EVERY request.""" 

import time 
import uuid 
from flask import current_app, g, request 

def register_middelware(app): 
    @app.before_request 
    def start_request(): 
        g.start_time = time.perf_counter() 
        g.request_id = request.headers.get("X-Request-ID") or str(uuid.uuid7()) 
        
    @app.after_request 
    def finish_request(response): 
        elapsed_ms = (time.perf_counter() - g.get("start_time", time.perf_counter())) * 1000 
        request_id = g.get("request_id", "-") 
        response.headers["X-Request-ID"]=request_id 
        response.headers["X-Response-Time-ms"]=f"{elapsed_ms: .2f}" 
        current_app.logger.info("%s %s %s -> %s (%.1f ms)", request_id, request.method, request.path, response.status_code, elapsed_ms ) 
        return response