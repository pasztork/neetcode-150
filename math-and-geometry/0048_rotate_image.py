class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        import math
        n = len(matrix)
        mid = (n - 1) / 2

        def rotate_cw_90(x: int, y: int) -> tuple[int, int]:
            nx = math.cos(3 * math.pi / 2) * (x - mid) - math.sin(3 * math.pi / 2) * (y - mid)
            ny = math.sin(3 * math.pi / 2) * (x - mid) + math.cos(3 * math.pi / 2) * (y - mid)
            return round(nx + mid), round(ny + mid)

        for i in range(n // 2):
            for j in range((n + 1) // 2):
                nxt = matrix[i][j]
                ni, nj = rotate_cw_90(i, j)
                for _ in range(4):
                    tmp = matrix[ni][nj]
                    matrix[ni][nj] = nxt
                    nxt = tmp
                    ni, nj = rotate_cw_90(ni, nj)


if __name__ == '__main__':
    s = Solution()
    matrix = [
        [1, 2],
        [3, 4]
    ]
    s.rotate(matrix)
    print(matrix)

    matrix = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]
    s.rotate(matrix)
    print(matrix)
