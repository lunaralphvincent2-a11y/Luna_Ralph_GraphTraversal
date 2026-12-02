from Graph import Graph


if __name__ == "__main__":
    graph = Graph(9)
    edges = [(0, 1), (0, 2), (1, 3), (1, 4), (2, 5), (4, 5), (6, 7)]

    for u, v in edges:
        graph.addEdge(u, v)

    components = graph.connectedComponents()

    print("Connected Components:", components)
    print("Number of Components:", len(components))
    print("Is Bipartite:", graph.isBipartite())
