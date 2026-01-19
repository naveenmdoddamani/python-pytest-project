import pytest
from unittest.mock import MagicMock, patch
from src.external_api import fetch_user, ExternalApiError

@pytest.mark.unit
def test_fetch_user_success_with_patch():
    fake_response = MagicMock()
    fake_response.status_code = 200
    fake_response.json.return_value = {"id": 1, "name": "Alice"}

    with patch("src.external_api.requests.get",return_value=fake_response) as mock_get:
        result = fetch_user(1, "http://fake.api")

        assert result["name"] == "Alice"
        mock_get.assert_called_once()
        callable_url = mock_get.call_args[0][0]
        