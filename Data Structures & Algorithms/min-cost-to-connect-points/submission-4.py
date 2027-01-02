class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        cost = 0
        pq = [[0, 0]]
        visited = set()

        

        while pq and len(visited) < len(points):
            d, v = heapq.heappop(pq)
            
            if v in visited:
                continue

            visited.add(v)
            x, y = points[v]

            for i in range(len(points)):
                if i in visited:
                    continue
                dx, dy = points[i]
                distance = abs(x - dx) + abs(y - dy)
                heapq.heappush(pq,[distance, i])
            
            cost += d
        
        return cost