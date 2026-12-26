class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        adj_list = defaultdict(list)
        path = set()

        for node_from, node_to in edges:
            adj_list[node_from].append(node_to)
            adj_list[node_to].append(node_from)


        def dfs(node, prev):
            if node in path:
                return False
            path.add(node)
            for neigh in adj_list[node]:
                if neigh == prev:
                    continue
                if not dfs(neigh, node):
                    return False
            return True
        

        if not dfs(0, -1):
            return False
        return len(path) == n

        