import pytest
from src.some import filter_by_currency, get_mask_card_number, calculate_taxes


@pytest.mark.parametrize(
    "prices, taxes, expected_prices",
        [
            # ([100.99, 160.00, 94.0], -1, ValueError('Неверный налоговый процент')),
            # ([100.99, 160.00, 0], 10, ValueError('Неверная цена')),
            ([100.99, 160.00, 94.0], 10, [111.09, 176.0, 103.4])
        ]
)
def test_calculate_taxes_tax_rate_error(prices, taxes, expected_prices):
    """ """
    # with pytest.raises(ValueError):
    #     calculate_taxes(prices, taxes)
    #
    # with pytest.raises(ValueError):
    #     calculate_taxes(prices, taxes)

    assert calculate_taxes(prices, taxes) == expected_prices



# используем параметризацию
@pytest.mark.parametrize(
    "card_number, expected_mask",
    [
        ("fa34567890123456", "Введен некоректный номер карты"),
        ("12345678901234567", "Введен некоректный номер карты"),
        ("123456789012345", "Введен некоректный номер карты"),
        ("1234567890123456", "1234 56** **** 3456\n")
    ]
)
def test_get_mask_card_number(card_number, expected_mask):
    """Проверяем корректный вывод get_mask_card_number с помощью параметризации"""
    assert get_mask_card_number(card_number) == expected_mask





def test_filter_by_currency_success(sample_transactions):
    """Тест корректной работы функции транзакций по валюте filter_by_currency"""
    filtered = filter_by_currency(sample_transactions, "RUB")
    result = list(filtered)


    assert len(result) == 2
    assert result[0]['id'] == 873106923
    assert result[0]['operationAmount']['amount'] == '43318.34'