import awsgi
from app import app  # Import the Flask app from app.py

def lambda_handler(event, context):
    return awsgi.response(app, event, context)
