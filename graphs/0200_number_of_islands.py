class Solution:
    def numIslands(self, grid: list[list[str]]) -> int:
        from collections import deque
        ans = 0
        for y in range(len(grid)):
            for x in range(len(grid[0])):
                if grid[y][x] == '0': continue
                q = deque([(x, y)])
                while q:
                    x, y = q.popleft()
                    if grid[y][x] == '0': continue
                    grid[y][x] = '0'
                    for dx, dy in ((-1, 0), (0, -1), (1, 0), (0, 1)):
                        nx, ny = x + dx, y + dy
                        if 0 <= ny < len(grid) and 0 <= nx < len(grid[0]) and grid[ny][nx] == '1': q.append((nx, ny))
                ans += 1
        return ans


s = Solution()
assert s.numIslands([
        ['0','1','1','1','0'],
        ['0','1','0','1','0'],
        ['1','1','0','0','0'],
        ['0','0','0','0','0']
    ]) == 1
assert s.numIslands([
    ['1','1','0','0','1'],
    ['1','1','0','0','1'],
    ['0','0','1','0','0'],
    ['0','0','0','1','1']
  ]) == 4
