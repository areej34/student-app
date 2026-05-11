"""
Unit tests for the Flask student-records app using pytest.
These tests run in the Unit Testing stage of the Jenkins pipeline.
"""
import pytest
from app import app, TEMPLATE


@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


def test_health_endpoint_returns_200(client):
    """Test 1: /health endpoint returns 200 OK with status=ok."""
    response = client.get('/health')
    assert response.status_code == 200
    assert response.get_json()['status'] == 'ok'


def test_health_endpoint_content_type(client):
    """Test 2: /health endpoint returns JSON."""
    response = client.get('/health')
    assert response.content_type == 'application/json'


def test_template_has_required_form_fields():
    """Test 3: HTML template contains the form fields required by Selenium tests."""
    assert 'name="name"' in TEMPLATE
    assert 'name="roll"' in TEMPLATE
    assert 'id="addBtn"' in TEMPLATE
    assert 'id="title"' in TEMPLATE


def test_template_has_student_records_heading():
    """Test 4: HTML template contains the page heading."""
    assert 'Student Records' in TEMPLATE


def test_add_route_rejects_get_request(client):
    """Test 5: /add only accepts POST, not GET."""
    response = client.get('/add')
    assert response.status_code == 405  # Method Not Allowed
