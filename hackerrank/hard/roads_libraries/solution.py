"""HackerRank - Roads and Libraries"""
def roadsAndLibraries(n, c_lib, c_road, cities):
    if c_lib <= c_road:
        return n * c_lib
    
    graph = {i: [] for i in range(1, n + 1)}
    for u, v in cities:
        graph[u].append(v)
        graph[v].append(u)
    
    visited = set()
    components = 0
    
    def dfs(node):
        visited.add(node)
        count = 1
        for neighbor in graph[node]:
            if neighbor not in visited:
                count += dfs(neighbor)
        return count
    
    total_cost = 0
    for city in range(1, n + 1):
        if city not in visited:
            size = dfs(city)
            total_cost += c_lib + (size - 1) * c_road
            components += 1
    
    return total_cost

if __name__ == "__main__":
    print(roadsAndLibraries(3, 2, 1, [[1,2],[3,1],[2,3]]))  # 4
