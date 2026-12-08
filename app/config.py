import os

class Config:     
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-only-change-me")     
    SQLALCHEMY_DATABASE_URI = os.environ.get("SQLALCHEMY_DATABASE_URI", "sqlite:///expense.db")     
    JWT_EXPIRES_MINUTES = int(os.environ.get("JWT_EXPIRES_MINUTES",10))
    SQLALCHEMY_ECHO = os.environ.get("SQLALCHEMY_ECHO", "0") == "1"

class TestConfig(Config):     
    SQLALCHEMY_DATABASE_URI = "sqlite:///test.db"     
    TESTING = True     
    SECRET_KEY = "test-secret-key"
    SQLALCHEMY_ECHO = os.environ.get("SQLALCHEMY_ECHO", "0") == "1"
    