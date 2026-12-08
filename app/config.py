import os 
from typing import ClassVar 
from sqlalchemy.pool import StaticPool

class Config:     
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-only-change-me")     
    SQLALCHEMY_DATABASE_URI = os.environ.get("SQLALCHEMY_DATABASE_URI", "sqlite:///expense.db")     
    JWT_EXPIRES_MINUTES = int(os.environ.get("JWT_EXPIRES_MINUTES",10))
    SQLALCHEMY_ECHO = os.environ.get("SQLALCHEMY_ECHO", "0") == "1"

class TestConfig(Config):
     # SQLALCHEMY_DATABASE_URI = "sqlite:///test.db" 
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:" 
    TESTING = True 
    SECRET_KEY = "LM-zQULHKloFJSQJ1F5boVN5mfmCoqlGgfBMuYocVrCggo7KN5DbkBDcl9gmvbXx7rlmQm7kmMCX6dueGbYZNQ" 
    SQLALCHEMY_ECHO = False 
    SQLALCHEMY_ENGINE_OPTIONS: ClassVar[dict] = { "connect_args": {"check_same_thread": False}, "poolclass": StaticPool, }
    