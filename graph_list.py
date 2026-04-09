class Graph:
    def __init__(self):
        self.adj_list = {}
    
    def add_vertex(self, vertex):
        if vertex not in self.adj_list:
            self.adj_list[vertex] = []
            
    def add_edges(self, vertex1, vertex2):
        if vertex1 in self.adj_list and vertex2 in self.adj_list:
            self.adj_list[vertex1].append(vertex2)
            self.adj_list[vertex2].append(vertex1)
            
    def display(self):
        for vertex in self.adj_list:
            print(f"{vertex}=> {self.adj_list[vertex]}")

g1 = Graph()
g1.add_vertex(1)
g1.add_vertex(2)
g1.add_vertex(3)
g1.add_edges(1, 2)
g1.add_edges(2, 3)

print(g1.adj_list)
g1.display()