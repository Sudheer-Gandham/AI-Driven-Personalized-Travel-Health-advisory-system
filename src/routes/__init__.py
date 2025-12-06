from flask import Blueprint

# Create a blueprint for the routes
main = Blueprint('main', __name__)

# Import route handlers here
from . import some_route_handler  # Example import, replace with actual route handlers

# Register routes
@main.route('/')
def home():
    return "Welcome to the Travel Health Mate!"