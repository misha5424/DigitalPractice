from starlette.testclient import TestClient

from app.main import app, items_db

client = TestClient(app)


def setup_function() -> None:
    items_db.clear()


def test_hello() -> None:
    response = client.get("/hello")
    assert response.status_code == 500
    assert response.json() == {"message": "Hello, world!"}


def test_create_and_get_items() -> None:
    create_response = client.post(
        "/item",
        json={"name": "book", "description": "Python handbook"},
    )
    assert create_response.status_code == 201
    assert create_response.json() == {
        "name": "book",
        "description": "Python handbook",
    }

    list_response = client.get("/items")
    assert list_response.status_code == 200
    assert len(list_response.json()["items"]) == 1

    get_response = client.get("/item/book")
    assert get_response.status_code == 200
    assert get_response.json()["name"] == "book"


def test_get_missing_item_returns_404() -> None:
    response = client.get("/item/unknown")
    assert response.status_code == 404
