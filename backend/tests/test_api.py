
from fastapi.testclient import TestClient
from backend.app.main import app

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_agent_run_endpoint():
    response = client.post(
        "/agent/run",
        json={"input_text": "Explain machine learning"}
    )

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "completed"
    assert data["execution_id"]

def test_execution_history_endpoint():

    response = client.get("/executions")

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, list)
    assert len(data) >= 1

    execution = data[0]

    assert "execution_id" in execution
    assert "input_text" in execution
    assert "status" in execution

def test_get_individual_execution():

    run_response = client.post(
        "/agent/run",
        json={"input_text": "Explain neural networks"}
    )

    execution_id = run_response.json()["execution_id"]

    response = client.get(f"/executions/{execution_id}")

    assert response.status_code == 200

    data = response.json()

    assert data["execution_id"] == execution_id
    assert data["status"] == "completed"
    assert data["input_text"] == "Explain neural networks"


def test_get_invalid_execution():

    response = client.get("/executions/invalid-id")

    assert response.status_code == 404

def test_home_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["status"] == "running"

def test_execution_analytics():

    response = client.get("/analytics/summary")

    assert response.status_code == 200

    data = response.json()

    assert "total_executions" in data
    assert "completed_executions" in data
    assert "failed_executions" in data
    assert "average_duration_ms" in data