from src.some import filter_by_currency, get_mask_card_number, calculate_taxes
from pprint import pprint


if __name__ == "__main__":
    print(calculate_taxes([100.99, 160.00, 94.0], 10))



    # print(get_mask_card_number("1234567890123456"))
    #
    # print(get_mask_card_number("fa34567890123456"))
    # print(get_mask_card_number("12345678901234567"))
    # print(get_mask_card_number("123456789012345"))