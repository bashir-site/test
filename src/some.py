from typing import Iterator


def filter_by_currency(transactions: list, currency: str) -> Iterator[dict]:
    """Функция возврата итератора,
    который поочередно выдает транзакции, по ключу code(например, USD)"""
    for transaction in transactions:
        if transaction.get("operationAmount", {}).get("currency", {}).get("code") == currency:
            yield transaction


def get_mask_card_number(number_card: str) -> str:
    """Функция скрытие номера карты"""
    if len(number_card) != 16 or not number_card.isdigit():
        return "Введен некоректный номер карты"
    else:
        card_mask = f"{number_card[0:-12]} {number_card[-12:-10]}** **** {number_card[-4:]}\n"
        return card_mask


def calculate_taxes(prices: list[float], tax_rate: float) -> list[float]:
    """Функция вычисляет стоимость товаров с учётом налога."""

    if tax_rate < 0:
        raise ValueError('Неверный налоговый процент')

    taxed_prices = []

    for price in prices:
        if price <= 0:
            raise ValueError('Неверная цена')
        tax = price * tax_rate / 100
        taxed_prices.append(round(price + tax,2))

    return taxed_prices