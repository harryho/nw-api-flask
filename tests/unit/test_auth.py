from app.models import User, UserRole


def test_login_success(client, app):
    with app.app_context():
        from app import db_session

        user = User(email="test@test.com", role=UserRole.VIEWER)
        user.set_password("TestPassword123!")
        db_session.add(user)
        db_session.commit()

        response = client.post(
            "/api/v1/auth/login", json={"email": "test@test.com", "password": "TestPassword123!"}
        )

        assert response.status_code == 200
        assert "access_token" in response.json
        assert "refresh_token" in response.json

        db_session.delete(user)
        db_session.commit()


def test_login_invalid_credentials(client):
    response = client.post(
        "/api/v1/auth/login", json={"email": "wrong@test.com", "password": "WrongPassword"}
    )

    assert response.status_code == 401


def test_unauthorized_access(client):
    response = client.get("/api/v1/categories/")
    assert response.status_code == 401
