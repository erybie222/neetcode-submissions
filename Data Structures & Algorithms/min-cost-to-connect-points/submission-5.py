class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        cost = 0
        pq = [[0, 0]]
        visited = set()

        adj = defaultdict(list)

        for i in range(len(points) - 1):
            for j in range(i + 1, len(points)):
                
                x1, y1 = points[i]
                x2, y2 = points[j]
                distance = abs(x2 - x1) + abs(y2 - y1)
                adj[i].append((distance, j))
                adj[j].append((distance, i))


        

        while pq and len(visited) < len(points):
            d, v = heapq.heappop(pq)
            
            if v in visited:
                continue

            visited.add(v)
            for distance, nei in adj[v]:
                if nei in visited:
                    continue
                heapq.heappush(pq,[distance, nei])
            
            cost += d
        
        return cost