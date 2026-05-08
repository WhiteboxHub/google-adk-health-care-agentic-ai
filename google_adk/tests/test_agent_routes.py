import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch, MagicMock

from app.main import app
from app.memory.in_memory import session_manager

client = TestClient(app)

@pytest.fixture
def mock_session_manager():
    with patch("app.main.session_manager") as mock_sm:
        yield mock_sm

@pytest.fixture
def mock_run_coordinator():
    with patch("app.main.run_client_coordiator") as mock_rc:
        yield mock_rc

def test_chat_endpoint_success(mock_run_coordinator, mock_session_manager):
    # Setup mock
    mock_run_coordinator.return_value = "Mocked agent response"
    
    # Define headers and payload
    headers = {"authtoken": "test-patient-123"}
    # Because request is defined as `request: str = Body(...)`, 
    # FastAPI expects a valid JSON string as the body.
    payload = "Hello, I need an appointment."
    
    # Make request
    response = client.post("/chat", headers=headers, json=payload)
    
    # Assertions
    assert response.status_code == 200
    assert response.json() == {"response": "Mocked agent response"}
    
    # Verify the coordinator was called correctly
    mock_run_coordinator.assert_called_once()
    args, kwargs = mock_run_coordinator.call_args
    assert kwargs.get("session_id") == "test-patient-123"
    assert kwargs.get("user_id") == "test-patient-123"
    # request is appended with patient ID in the endpoint
    assert "patient_id = test-patient-123" in args[1]

def test_chat_endpoint_missing_token():
    # Payload
    payload = "Hello, I need an appointment."
    
    # Make request without header
    response = client.post("/chat", json=payload)
    
    # Assertions - should fail validation since authtoken is not present
    assert response.status_code == 422 # FastAPI validation error for missing header
    
def test_chat_endpoint_empty_token():
    # Payload
    payload = "Hello."
    
    # Make request with empty header
    response = client.post("/chat", headers={"authtoken": ""}, json=payload)
    
    # Assertions - the get_patient_id dependency raises 401 if not patient_id
    assert response.status_code == 401
    assert response.json() == {"detail": "patient id missing in the header"}
