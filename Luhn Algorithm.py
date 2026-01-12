from unicodedata import digit


def verify_card_number(card_number):
    clean_number = card_number.replace("-", "").replace(" ", "")

    if not clean_number.isdigit():
        return "INVALID!"

    total = 0
    is_second = False  # Start with False since we process from rightmost

    # Process from right to left
    for i in range(len(clean_number) - 1, -1, -1):
        digit = int(clean_number[i])

        if is_second:
            doubled = digit * 2
            if doubled > 9:
                doubled -= 9
            total += doubled
        else:
            total += digit

        # Toggle the flag for next iteration
        is_second = not is_second

    # Check result
    if total % 10 == 0:
        return "VALID!"
    else:
        return "INVALID!"




print(verify_card_number('4111-1111-1111-1111'))
print(verify_card_number('453914889'))
print(verify_card_number('1234 5678 9012 3456'))