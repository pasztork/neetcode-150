class KthLargest:

    def __init__(self, k: int, nums: list[int]):
        from heapq import heapify, heappop
        self.min_heap, self.k = nums, k
        heapify(self.min_heap)
        while len(self.min_heap) > k:
            heappop(self.min_heap)

    def add(self, val: int) -> int:
        from heapq import heappop, heappush
        heappush(self.min_heap, val)
        while len(self.min_heap) > self.k:
            heappop(self.min_heap)
        return self.min_heap[0]


kth_largest = KthLargest(3, [1, 2, 3, 3])
assert kth_largest.add(3) == 3
assert kth_largest.add(5) == 3
assert kth_largest.add(6) == 3
assert kth_largest.add(7) == 5
assert kth_largest.add(8) == 6
