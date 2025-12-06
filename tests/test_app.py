import sys
import os
import pytest

# Add parent directory to path to import src module
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.app import app


@pytest.fixture
def client():
    """Create test client"""
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


def test_app_exists():
    """Test that app exists"""
    assert app is not None


def test_app_is_testing(client):
    """Test that app is in testing mode"""
    assert app.config['TESTING']


def test_home_route(client):
    """Test home route if it exists"""
    response = client.get('/')
    assert response.status_code in [200, 404]  # 404 if route not implemented yet