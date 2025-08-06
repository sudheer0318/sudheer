class Graph:
    def __intit__(self):
        self.d={}
    def add_edge(self,u,v):
        if u not in self.d:
            self.d[u]=[]
        if v not in self.d:
            self.d[v]=[]
        self.d[v].append(v)
        self.d[v].append(u)
    def display(self):
        print(self.d)