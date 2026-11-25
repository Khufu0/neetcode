class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        heap = []
        freqs = defaultdict(int)

        for n in nums:
            freqs[n] += 1
            heapq.heappush(heap, (-freqs[n], n))
        res = []
        while len(res) < k:
            x = heapq.heappop(heap)[1]
            if x not in res:
                res.append(x)
        return res