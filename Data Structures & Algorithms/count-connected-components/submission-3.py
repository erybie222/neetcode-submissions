class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        visited = set()
        adjMap = defaultdict(list)
        paths = 0

        def dfs(node):
            if node in visited:
                return
            visited.add(node)
            for nei in adjMap[node]:
                dfs(nei)
        
        for n1, n2 in edges:
            adjMap[n1].append(n2)
            adjMap[n2].append(n1)
        
        for i in range(n):
            if i not in visited:
                dfs(i)
                paths += 1
        return paths
