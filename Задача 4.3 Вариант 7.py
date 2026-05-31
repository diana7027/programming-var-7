import sys

class Graph:
    def __init__(self, vertices):
        self.V = vertices
        self.graph = [[0] * vertices for _ in range(vertices)]
    
    def add_edge(self, u, v, w):
        self.graph[u][v] = w
        self.graph[v][u] = w
    
    def min_distance(self, dist, visited):
        min_dist = sys.maxsize
        min_index = -1
        
        for v in range(self.V):
            if not visited[v] and dist[v] <= min_dist:
                min_dist = dist[v]
                min_index = v
        return min_index
    
    def print_path(self, parent, j):
        if parent[j] == -1:
            print(j, end="")
            return
        self.print_path(parent, parent[j])
        print(f" -> {j}", end="")
    
    def dijkstra(self, src, dest):
        dist = [sys.maxsize] * self.V
        dist[src] = 0
        visited = [False] * self.V
        parent = [-1] * self.V
        
        print("Алгоритм Дейкстры")
        print(f"Стартовая вершина: {src}")
        print(f"Конечная вершина: {dest}")
        print("\nПошаговый процесс:\n")
        
        for count in range(self.V):
            u = self.min_distance(dist, visited)            
            if u == -1:
                break
            
            visited[u] = True
            print(f"Шаг {count + 1}: Посещаем вершину {u}")
            print(f"  Текущие расстояния: {dist}")
            
            for v in range(self.V):
                if (self.graph[u][v] > 0 and 
                    not visited[v] and 
                    dist[v] > dist[u] + self.graph[u][v]):
                    
                    dist[v] = dist[u] + self.graph[u][v]
                    parent[v] = u
                    print(f"  Обновлён путь до {v}: {dist[v]} (через {u})")
        
        print("результат:")        
        if dist[dest] == sys.maxsize:
            print(f"Путь из {src} в {dest} не существует!")
            return None, None
        
        print(f"Кратчайшее расстояние: {dist[dest]}")
        print(f"Кратчайший путь: ", end="")
        self.print_path(parent, dest)
        print()        
        return dist[dest], parent

def main():
    n = int(input("Введите количество вершин: "))    
    g = Graph(n)    
    print("\nВведите рёбра (через пробел)")
    print("Для завершения введите пустую строку")
    while True:
        edge = input("Ребро: ").strip()
        if not edge:
            break
        u, v, w = map(int, edge.split())
        g.add_edge(u, v, w)
    
    src = int(input("\nВведите начальную вершину: "))
    dest = int(input("Введите конечную вершину: "))    
    g.dijkstra(src, dest)

if __name__ == "__main__":
    main()
