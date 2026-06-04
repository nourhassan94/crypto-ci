from crypto import get_bitcoin_price
import requests

def test_get_bitcoin_price(monkeypatch):
    class MockResponse:
        def json(self):
            return {
                "bpi": {
                    "USD": {
                        "rate_float": 50000.0
                    }
                }
            }

    def mock_get(*args, **kwargs):
        return MockResponse()

    monkeypatch.setattr(requests, "get", mock_get)

    price = get_bitcoin_price()

    assert price == 50000.0
