class Graph:
    def __init__(self, vertex):
        self.vertex = vertex
        self.matrix = [[0]*vertex for _ in range(vertex)]
    
    def add_edge(self, u, v, weight=None, d = 'u'):
        if 0 <= u < self.vertex and 0 <= v < self.vertex:
            if weight is None:
                if d == 'u':
                    self.matrix[u][v] = 1
                    self.matrix[v][u] = 1
                elif d == 'd':
                    self.matrix[u][v] = 1
            else:
                self.matrix[u][v] = weight
                self.matrix[v][u] = weight

    def print_adj_list(self):
        for i in self.matrix:
            print(' '.join(map(str, i)))

    def dfs(self, start_node):
        visited = [False]* self.vertex
        stack=[start_node]
        while stack:
            v = stack.pop()
            if not visited[v]:
                print(v, end=" ")
                visited[v]= True
                for i in range(self.vertex):
                    if self.matrix[v][i] == 1 and not visited[i]:
                        stack.append(i)
    
    
    def bfs(self, start_node):
        visited = [False]*self.vertex
        queue = [start_node]
        while queue:
            v = queue.pop(0)
            if not visited[v]:
                print(v, end=" ")
                visited[v]= True
                for i in range(self.vertex):
                    if self.matrix[v][i] and not visited[i]:
                        queue.append(i)

g = Graph(6)
g.add_edge(0,1)
g.add_edge(0,2)
g.add_edge(1,3)
g.add_edge(3,4)
g.add_edge(3,5)
g.bfs(0)