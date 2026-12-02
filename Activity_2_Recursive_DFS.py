from Graph import Graph


if __name__ == "__main__":
    graph = Graph(9)
    edges = [(0, 1), (0, 2), (1, 3), (1, 4), (2, 5), (4, 5), (6, 7)]

    for u, v in edges:
        graph.addEdge(u, v)

    print("Recursive DFS from vertex 0:")
    print(graph.dfsFrom(0))
