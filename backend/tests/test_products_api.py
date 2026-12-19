from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_create_product_returns_created_product():
    response = client.post(
        "/products",
        json={
            "name": "Bread Omelette",
            "description": "Omelette served with toasted bread",
            "category": "NON_VEG",
            "price_paise": 6000,
        },
    )

    assert response.status_code == 201
    payload = response.json()
    assert payload["name"] == "Bread Omelette"
    assert payload["category"] == "NON_VEG"
    assert payload["price_paise"] == 6000
    assert payload["is_active"] is True
    assert payload["is_available"] is True
    assert "id" in payload
    assert "created_at" in payload
    assert "updated_at" in payload


def test_create_product_rejects_invalid_price():
    response = client.post(
        "/products",
        json={
            "name": "Bread Omelette",
            "category": "NON_VEG",
            "price_paise": 0,
        },
    )

    assert response.status_code == 422
