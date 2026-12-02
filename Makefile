
.PHONY: run routes health     

APP  ?= app 
HOST ?= 127.0.0.1 
PORT ?= 5000     

help:     
	@echo "Usage: make <target>"     
	@echo "  run    - Run the expense API server"     
	@echo "  routes - Display the available routes in the API"     
	@echo "  health - Check the health of the API server"     
	
run:     
		uv run flask --app app run --debug   
		
routes:     
		uv run flask --app app routes     
		
health:     
		http http://$(HOST):$(PORT)/health  