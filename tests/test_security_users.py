"""Phase-1 authz regression tests. Run with: pytest -q tests/test_security_users.py"""
import os
from datetime import datetime, timezone
from types import SimpleNamespace

# Required only for importing the project's Settings in an isolated test environment.
os.environ.setdefault("DATABASE_URL", "postgresql+psycopg2://localhost/unused_for_tests")
os.environ.setdefault("JWT_SECRET_KEY", "local-test-secret-not-for-production")

import pytest
from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient

from app.api.deps import get_current_user, is_admin, require_admin
from app.api.routes.users import router
from app.database.session import get_db


def make_user(user_id, role="student"):
    return SimpleNamespace(
        id=user_id, full_name="Test User", email=f"user{user_id}@example.com",
        username=f"user{user_id}", password_hash="secret-must-not-appear",
        is_active=True, created_at=datetime(2026, 1, 1, tzinfo=timezone.utc),
        roles=[SimpleNamespace(role=SimpleNamespace(name=role))]
    )


class FakeQuery:
    def __init__(self, db):
        self.db = db
    def all(self):
        return list(self.db.users.values())
    def filter(self, expression):
        # The tests supply one user where querying by id has deterministic results.
        self.db.filter_expression = expression
        return self
    def first(self):
        return self.db.next_user


class FakeDB:
    def __init__(self, users=None, next_user=None):
        self.users = {u.id: u for u in (users or [])}
        self.next_user = next_user
        self.deleted = []
    def query(self, _model):
        return FakeQuery(self)
    def delete(self, user):
        self.deleted.append(user)
    def commit(self):
        pass


def make_client(db):
    app = FastAPI()
    app.include_router(router)
    app.dependency_overrides[get_db] = lambda: db
    return app, TestClient(app)


def test_anonymous_user_cannot_list_users():
    _app, client = make_client(FakeDB())
    assert client.get("/users/").status_code == 401


def test_anonymous_user_cannot_delete_users():
    _app, client = make_client(FakeDB())
    assert client.delete("/users/2").status_code == 401


def test_non_admin_cannot_use_admin_dependency():
    with pytest.raises(HTTPException) as exc:
        require_admin(make_user(1, role="student"))
    assert exc.value.status_code == 403


def test_admin_can_list_users_without_password_hash():
    admin = make_user(1, role="admin")
    student = make_user(2)
    app, client = make_client(FakeDB(users=[admin, student]))
    app.dependency_overrides[require_admin] = lambda: admin
    response = client.get("/users/")
    assert response.status_code == 200
    assert len(response.json()) == 2
    assert "password_hash" not in response.text


def test_student_cannot_view_other_user():
    student = make_user(1)
    app, client = make_client(FakeDB(next_user=make_user(2)))
    app.dependency_overrides[get_current_user] = lambda: student
    assert client.get("/users/2").status_code == 403


def test_admin_can_delete_another_user():
    admin = make_user(1, role="admin")
    student = make_user(2)
    db = FakeDB(next_user=student)
    app, client = make_client(db)
    app.dependency_overrides[require_admin] = lambda: admin
    assert client.delete("/users/2").status_code == 200
    assert db.deleted == [student]


def test_admin_cannot_delete_self():
    admin = make_user(1, role="admin")
    app, client = make_client(FakeDB(next_user=admin))
    app.dependency_overrides[require_admin] = lambda: admin
    assert client.delete("/users/1").status_code == 400
