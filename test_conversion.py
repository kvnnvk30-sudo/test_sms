import pytest
from unittest.mock import MagicMock
from app import CurrencyConverter


@pytest.fixture
def mock_api():
    return MagicMock()

@pytest.fixture
def converter(mock_api):
    return CurrencyConverter(api_service=mock_api)



def test_conversion(converter, mock_api):
    mock_api.exchange_rate.return_value = 80.0
    result = converter.currency_converter(10)

    # 3. Проверяем, что наш код правильно умножил 10 на 80.0
    assert result == 800.0