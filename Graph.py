from collections import deque


class Graph:
    def __init__(self, V):
        self.__V = V
        self.__adj = [[] for _ in range(V)]

    def addEdge(self, u, v):
        self.__adj[u].append(v)
        self.__adj[v].append(u)  # Remove this line to make the graph directed.

    def neighbors(self, u):
        return self.__adj[u]

    def printGraph(self):
        for vertex in range(self.__V):
            print(f"{vertex}: {self.__adj[vertex]}")

    def dfsFrom(self, start):
        visited = [False] * self.__V
        order = []

        def visit(u):
            visited[u] = True
            order.append(u)

            for v in self.neighbors(u):
                if not visited[v]:
                    visit(v)

        visit(start)
        return order

    def iterativeDFS(self, start):
        visited = [False] * self.__V
        stack = [start]
        order = []

        while stack:
            u = stack.pop()

            if visited[u]:
                continue

            visited[u] = True
            order.append(u)

            for v in reversed(self.neighbors(u)):
                if not visited[v]:
                    stack.append(v)

        return order

    def bfs(self, start):
        visited = [False] * self.__V
        distance = [-1] * self.__V
        parent = [-1] * self.__V
        queue = deque()

        visited[start] = True
        distance[start] = 0
        queue.append(start)
        order = []

        while queue:
            u = queue.popleft()
            order.append(u)

            for v in self.neighbors(u):
                if not visited[v]:
                    visited[v] = True
                    distance[v] = distance[u] + 1
                    parent[v] = u
                    queue.append(v)

        return order, distance, parent

    def connectedComponents(self):
        visited = [False] * self.__V
        components = []

        for vertex in range(self.__V):
            if not visited[vertex]:
                component = []
                stack = [vertex]
                visited[vertex] = True

                while stack:
                    u = stack.pop()
                    component.append(u)

                    for v in self.neighbors(u):
                        if not visited[v]:
                            visited[v] = True
                            stack.append(v)

                components.append(component)

        return components

    def isBipartite(self):
        colors = [-1] * self.__V

        for start in range(self.__V):
            if colors[start] != -1:
                continue

            queue = deque([start])
            colors[start] = 0

            while queue:
                u = queue.popleft()

                for v in self.neighbors(u):
                    if colors[v] == -1:
                        colors[v] = 1 - colors[u]
                        queue.append(v)
                    elif colors[v] == colors[u]:
                        return False

        return True


if __name__ == "__main__":
    graph = Graph(9)

    edges = [
        (0, 1), (0, 2), (1, 3), (1, 4),
        (2, 5), (4, 5), (6, 7)
    ]

    for u, v in edges:
        graph.addEdge(u, v)

    print("Adjacency List:")
    graph.printGraph()

    print("\nRecursive DFS from vertex 0:")
    print(graph.dfsFrom(0))

    print("\nIterative DFS from vertex 0:")
    print(graph.iterativeDFS(0))

    order, distances, parents = graph.bfs(0)
    print("\nBFS from vertex 0:")
    print("Visit Order:", order)
    print("Distances:", distances)
    print("Parents:", parents)

    print("\nConnected Components:")
    print(graph.connectedComponents())
    print("Number of Components:", len(graph.connectedComponents()))

    print("\nIs the graph bipartite?")
    print(graph.isBipartite())
