def number_pattern(n):
    # Validation FIRST (before using n in range())
    if not isinstance(n, int):
        return 'Argument must be an integer value.'
    if n < 1:
        return 'Argument must be an integer greater than 0.'

    numbers = ''
    for num in range(1, n + 1):
        numbers += str(num)
        if num < n:  # Add space only if not the last number
            numbers += ' '
    return numbers
print(number_pattern(12))
