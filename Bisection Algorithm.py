def square_root_bisection(num, tolerance=1e-10, iterations=1000):
    if num < 0:
        raise ValueError("Square root of negative number is not defined in real numbers")

    if num == 1 or num == 0:
        print(f'The square root of {num} is {num}')
        return num

    low = 0
    high = max(1, num)

    for iteration in range(iterations):
        mid = (low + high) / 2
        mid_squared = mid * mid

        if num == 0:

            rel_error = 0
        else:
            rel_error = abs(mid_squared - num) / num
        if num < 1:
            if rel_error < tolerance:
                print(f"The square root of {num} is approximately {mid}")
                return mid

        if num > 1:
            if abs(mid_squared - num) < tolerance:
                print(f"The square root of {num} is approximately {mid}")
                return mid

        if mid_squared < num:
            low = mid

        else:
            high = mid

    print(f'Failed to converge within {iterations} iterations')
    return None


square_root_bisection(0.001, 1e-7, 50)
square_root_bisection(0)
square_root_bisection(0.25, 1e-7, 50)
square_root_bisection(1)
square_root_bisection(81, 1e-3, 50)