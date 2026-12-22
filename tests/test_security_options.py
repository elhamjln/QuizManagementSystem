
import os
from types import SimpleNamespace

os.environ.setdefault(
    "DATABASE_URL",
    "postgresql+psycopg2://localhost/unused_for_tests"
)
os.environ.setdefault(
    "JWT_SECRET_KEY",
    "local-test-secret-not-for-production"
)

from fastapi import FastAPI
from fastapi.testclient import TestClient

from app.api.routes.options import router
from app.database.session import get_db


class FakeDB:
    def query(self, model):
        return self

    def all(self):
        return [
            SimpleNamespace(
                id=1,
                question_id=5,
                text="Option A",
                is_correct=True
            )
        ]


def test_options_do_not_expose_correct_answers():
    app = FastAPI()
    app.include_router(router)
    app.dependency_overrides[get_db] = lambda: FakeDB()

    client = TestClient(app)
    response = client.get("/options/")

    assert response.status_code == 200
    assert response.json() == [
        {
            "id": 1,
            "question_id": 5,
            "text": "Option A"
        }
    ]
