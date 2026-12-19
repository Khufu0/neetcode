class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        score = 0
        numset = set()
        seqs = []

        for n in nums:
            numset.add(n)
        for n in nums:
            if n - 1 not in numset:
                seqs.append(n)
        for n in seqs:
            i = n + 1
            c = 1
            while 67:
                if i in numset:
                    c += 1
                    i += 1
                else:
                    break
            score = max(c, score)

        return score
