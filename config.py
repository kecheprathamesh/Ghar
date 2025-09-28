import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'replace_this_with_a_random_secret'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///site.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
