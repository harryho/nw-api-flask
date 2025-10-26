def test_get_categories(client, auth_headers):
    response = client.get("/api/v1/categories/", headers=auth_headers)
    assert response.status_code == 200
    assert isinstance(response.json, dict)
    assert "data" in response.json
    assert isinstance(response.json["data"], list)
    assert response.json["page"] == 1
    assert response.json["per_page"] == 20


def test_create_category(client, auth_headers):
    import uuid
    unique_name = f"Test Category {uuid.uuid4().hex[:8]}"
    
    response = client.post(
        "/api/v1/categories/",
        headers=auth_headers,
        json={"name": unique_name, "description": "Test Description"},
    )
    assert response.status_code == 201
    assert response.json["name"] == unique_name
    
    # Clean up
    category_id = response.json["id"]
    client.delete(f"/api/v1/categories/{category_id}", headers=auth_headers)


def test_get_category_by_id(client, auth_headers, sample_category):
    response = client.get(f"/api/v1/categories/{sample_category.id}", headers=auth_headers)
    assert response.status_code == 200
    assert response.json["name"] == sample_category.name


def test_update_category(client, auth_headers, sample_category):
    response = client.put(
        f"/api/v1/categories/{sample_category.id}",
        headers=auth_headers,
        json={"name": "Updated Category", "description": "Updated Description"},
    )
    assert response.status_code == 200
    assert response.json["name"] == "Updated Category"


def test_delete_category(client, auth_headers, sample_category):
    response = client.delete(f"/api/v1/categories/{sample_category.id}", headers=auth_headers)
    assert response.status_code == 204
