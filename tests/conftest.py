import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

import pytest
from app import create_app
from app.models import User, UserRole, Category, Supplier, Product


@pytest.fixture(scope="session")
def app():
    app = create_app("testing")
    yield app


@pytest.fixture(scope="function")
def client(app):
    return app.test_client()


@pytest.fixture(scope="function")
def auth_headers(client, app):
    from app import db_session as session
    
    with app.app_context():
        user = User(email="test_admin@test.com", role=UserRole.ADMIN)
        user.set_password("TestPassword123!")
        session.add(user)
        session.commit()

        response = client.post(
            "/api/v1/auth/login",
            json={"email": "test_admin@test.com", "password": "TestPassword123!"},
        )
        token = response.json["access_token"]

        session.query(User).filter_by(email="test_admin@test.com").delete()
        session.commit()

        return {"Authorization": f"Bearer {token}"}


@pytest.fixture(scope="function")
def sample_category(app):
    from app import db_session as session
    
    with app.app_context():
        category = Category(name="Test Category", description="Test Description")
        session.add(category)
        session.commit()
        yield category
        session.delete(category)
        session.commit()


@pytest.fixture(scope="function")
def sample_supplier(app):
    from app import db_session as session
    
    with app.app_context():
        supplier = Supplier(
            name="Test Supplier",
            contact_name="Test Contact",
            email="test@supplier.com",
            phone="123456789",
            address="Test Address",
        )
        session.add(supplier)
        session.commit()
        yield supplier
        session.delete(supplier)
        session.commit()


@pytest.fixture(scope="function")
def sample_product(app, sample_category, sample_supplier):
    from app import db_session as session
    
    with app.app_context():
        product = Product(
            name="Test Product",
            description="Test Description",
            price=10.00,
            stock=100,
            category_id=sample_category.id,
            supplier_id=sample_supplier.id,
        )
        session.add(product)
        session.commit()
        yield product
        session.delete(product)
        session.commit()
