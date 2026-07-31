from copy import deepcopy

import pytest
from fastapi.testclient import TestClient

from src import app as app_module


@pytest.fixture(autouse=True)
def reset_activities():
    original = deepcopy(app_module.activities)
    app_module.activities = deepcopy(original)
    yield
    app_module.activities = deepcopy(original)


client = TestClient(app_module.app)


def test_signup_rejects_duplicate_email():
    response = client.post(
        "/activities/Chess Club/signup?email=michael@mergington.edu"
    )

    assert response.status_code == 400
    assert response.json() == {"detail": "Student is already signed up"}
    assert len(app_module.activities["Chess Club"]["participants"]) == 2
