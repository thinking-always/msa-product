from app import app


def test_healthz():
    assert app.test_client().get("/healthz").status_code == 200


def test_unknown_product():
    assert app.test_client().get("/api/products/999").status_code == 404
