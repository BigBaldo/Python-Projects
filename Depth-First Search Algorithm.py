def dfs(adj_matrix, node):

    n = len(adj_matrix)

    visited = [False] * n

    result = []

    stack = [node]

    while stack:
        node = stack.pop()
        if not visited[node]:
            visited[node] = True
            result.append(node)

        for neighbour in range(n):
            if adj_matrix[node][neighbour] == 1 and not visited[neighbour]:
                stack.append(neighbour)

    return result
