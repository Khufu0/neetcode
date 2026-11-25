class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        heap = []
        freqs = Counter(nums)
        for n, f in freqs.items():
            heapq.heappush(heap, (-f, n))
        return [heapq.heappop(heap)[1] for _ in range(k)]