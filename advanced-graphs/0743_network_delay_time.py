class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        prev_size, dist = 0, {k: 0}
        while prev_size < len(dist):
            prev_size, min_node, min_d = len(dist), None, float('inf')
            for u, v, t in times:
                if u not in dist or v in dist:
                    continue
                if dist[u] + t < min_d:
                    min_node, min_d = v, dist[u] + t
            if min_node:
                dist[min_node] = min_d
        return -1 if len(dist) != n else max(dist.values())


s = Solution()
assert s.networkDelayTime([[1, 2, 1], [2, 3, 1], [1, 4, 4], [3, 4, 1]], 4, 1) == 3
assert s.networkDelayTime([[1, 2, 1],[2, 3, 1]], 3, 2)
