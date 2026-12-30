class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        pq = [] # dist, node
        heapq.heappush(pq, (0, k))
        visited = set()

        adjMap = defaultdict(list)
        for time in times:
            u, v, t = time
            adjMap[u].append((v, t))

        while pq:
            d, u = heapq.heappop(pq)

            if u in visited:
                continue

            visited.add(u)

            if len(visited) == n:
                return d

            for v, t in adjMap[u]:
                if v not in visited:
                    heapq.heappush(pq, (t + d, v))
            
        return -1