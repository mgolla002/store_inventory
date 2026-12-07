from inventory.main import app


def test_known_sku():
    r = app.test_client().get("/stock/A100")
    assert r.status_code == 200
    assert r.get_json()["low"] is False


def test_unknown_sku():
    assert app.test_client().get("/stock/ZZZ").status_code == 404


def test_low_stock_list():
    data = app.test_client().get("/low-stock").get_json()
    assert data["count"] == 2
    assert set(data["items"]) == {"B200", "C300"}