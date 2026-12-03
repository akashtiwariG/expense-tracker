
.PHONY: run routes health shell    

APP  ?= app 
HOST ?= 127.0.0.1 
PORT ?= 5000     

help:     
	@echo "Usage: make <target>"     
	@echo "  run    - Run the expense API server"     
	@echo "  routes - Display the available routes in the API"     
	@echo "  health - Check the health of the API server"  
	@echo "  secret - Generate a JWT secret"   
	
run:     
		uv run --env-file .env flask --app $(APP) run --debug --host $(HOST) --port $(PORT)

shell:## Interactive Flask shell with app context + .env    
		uv run --env-file .env flask --app $(APP) shell

		
routes:     
		uv run flask --app $(APP) routes     
		
health:     
		http http://$(HOST):$(PORT)/health  

secret:     
		uv run python -c "import secrets; print(secrets.token_urlsafe(64))"