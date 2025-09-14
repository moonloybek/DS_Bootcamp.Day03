import pytest
from financial import fetch_financials


def test_total_revenue_msft():
    """Проверяем, что для тикера MSFT функция возвращает данные по Total Revenue"""
    result = fetch_financials("MSFT", "Total Revenue")
    assert isinstance(result, tuple)
    assert "Total Revenue" in result[0]
    assert len(result) > 1


def test_return_type():
    """Функция всегда должна возвращать tuple"""
    result = fetch_financials("AAPL", "Total Revenue")
    assert isinstance(result, tuple)


def test_invalid_ticker():
    """Если тикер неправильный — должно быть исключение"""
    with pytest.raises(Exception):
        fetch_financials("INVALID123", "Total Revenue")


def test_invalid_field():
    """Если поле неправильное — должно быть исключение"""
    with pytest.raises(Exception):
        fetch_financials("MSFT", "NonExistingField")
