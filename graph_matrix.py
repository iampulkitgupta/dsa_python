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
    
    


gra = Graph(4)
print(gra.vertex)
# print(gra.adj_list)
gra.add_edge(0, 1)
gra.add_edge(0, 3)
gra.add_edge(2, 3)
gra.add_edge(1, 3)
print(gra.matrix)

gra.print_adj_list()


