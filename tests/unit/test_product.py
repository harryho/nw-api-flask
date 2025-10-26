def test_get_products(client, auth_headers):
    response = client.get("/api/v1/products/", headers=auth_headers)
    assert response.status_code == 200
    assert isinstance(response.json, dict)
    assert "data" in response.json
    assert isinstance(response.json["data"], list)


def test_get_product_by_id(client, auth_headers, sample_product):
    response = client.get(f"/api/v1/products/{sample_product.id}", headers=auth_headers)
    assert response.status_code == 200
    assert response.json["name"] == sample_product.name


def test_create_product(client, auth_headers, sample_category, sample_supplier):
    response = client.post(
        "/api/v1/products/",
        headers=auth_headers,
        json={
            "name": "New Product",
            "description": "New Description",
            "price": "25.50",
            "stock": 50,
            "category_id": sample_category.id,
            "supplier_id": sample_supplier.id,
        },
    )
    assert response.status_code == 201
    assert response.json["name"] == "New Product"
