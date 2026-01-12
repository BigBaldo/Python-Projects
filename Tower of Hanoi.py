def hanoi_solver(n):

    rod = [list(range(n, 0, -1)), [], []]
    results = []
    results.append(f"{rod[0]} {rod[1]} {rod[2]}")

    total_moves = (1 << n) - 1

    if n % 2 == 0:
        for move in range(1, total_moves + 1):
            if move % 3 == 1:
                if not rod[0] or (rod[1] and rod[1][-1] < rod[0][-1]):
                    rod[0].append(rod[1].pop())
                else:
                    rod[1].append(rod[0].pop())

            if move % 3 == 2:
                if not rod[0] or (rod[2] and rod[2][-1] < rod[0][-1]):
                    rod[0].append(rod[2].pop())
                else:
                    rod[2].append(rod[0].pop())

            if move % 3 == 0:
                if not rod[1] or (rod[2] and rod[2][-1] < rod[1][-1]):
                    rod[1].append(rod[2].pop())
                else:
                    rod[2].append(rod[1].pop())
            results.append(f"{rod[0]} {rod[1]} {rod[2]}")

    else:
        for move in range(1, total_moves + 1):
            if move % 3 == 1:
                if not rod[0] or (rod[2] and rod[2][-1] < rod[0][-1]):
                    rod[0].append(rod[2].pop())
                else:
                    rod[2].append(rod[0].pop())

            if move % 3 == 2:
                if not rod[0] or (rod[1] and rod[1][-1] < rod[0][-1]):
                    rod[0].append(rod[1].pop())
                else:
                    rod[1].append(rod[0].pop())

            if move % 3 == 0:
                if not rod[1] or (rod[2] and rod[2][-1] < rod[1][-1]):
                    rod[1].append(rod[2].pop())
                else:
                    rod[2].append(rod[1].pop())
            results.append(f"{rod[0]} {rod[1]} {rod[2]}")

    return "\n".join(results)

print(hanoi_solver(3))