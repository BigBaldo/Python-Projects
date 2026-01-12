def adjacency_list_to_matrix(list = dict):

    all_vertices = set()

    all_vertices.update(list.keys())

    for neighbours in list.values():
        all_vertices.update(neighbours)

    vertices = sorted(all_vertices)

    vertex_to_index = {vertex: i for i, vertex in enumerate(vertices)}

    n = len(vertices)

    adj_matrix = [[0] * n for _ in range(n)]

    for vertex, neighbours in list.items():
        if vertex in vertex_to_index:
            i = vertex_to_index[vertex]
            for neighbour in neighbours:
                if neighbour in vertex_to_index:
                    j = vertex_to_index[neighbour]
                    adj_matrix[i][j] = 1

    for row in adj_matrix:
        print(row)

    return adj_matrix



adjacency_list_to_matrix({0: [1, 2], 1: [2], 2: [0, 3], 3: [2]})

