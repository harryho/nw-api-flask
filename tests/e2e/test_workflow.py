def test_full_workflow(client):
    login_response = client.post(
        "/api/v1/auth/login",
        json={"email": "admin@northwind.com", "password": "Admin123!"},
    )
    assert login_response.status_code == 200
    token = login_response.json["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    categories_response = client.get("/api/v1/categories/", headers=headers)
    assert categories_response.status_code == 200
    assert len(categories_response.json["data"]) > 0

    products_response = client.get("/api/v1/products/", headers=headers)
    assert products_response.status_code == 200
    assert len(products_response.json["data"]) > 0

    if products_response.json["data"]:
        product_id = products_response.json["data"][0]["id"]
        product_detail = client.get(f"/api/v1/products/{product_id}", headers=headers)
        assert product_detail.status_code == 200
        assert "category" in product_detail.json
        assert "supplier" in product_detail.json

    suppliers_response = client.get("/api/v1/suppliers/", headers=headers)
    assert suppliers_response.status_code == 200
    assert len(suppliers_response.json["data"]) > 0
