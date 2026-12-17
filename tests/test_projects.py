from fastapi.testclient import TestClient

from app import app

client = TestClient(app)

REQUIRED_FIELDS = {"id", "title", "problem", "approach", "result", "tags"}


def test_projects_returns_a_list():
    response = client.get("/api/projects")
    assert response.status_code == 200
    projects = response.json()
    assert isinstance(projects, list)
    assert len(projects) >= 1


def test_each_project_has_required_fields():
    projects = client.get("/api/projects").json()
    for project in projects:
        assert REQUIRED_FIELDS <= project.keys()