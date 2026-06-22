import os

class Config:
    SECRET_KEY = 'your-secret-key-change-this-in-production'
    SQLALCHEMY_DATABASE_URI = 'postgresql://sasha:sasha@localhost/sasha_db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False