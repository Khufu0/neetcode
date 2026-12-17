class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        u = []
        d = deque()
        n = len(nums)
        for i in range(n):
            u.append(nums[i] if i == 0 else nums[i] * u[i-1])
        for i in reversed(range(n)):
            d.appendleft(nums[i] if i == n - 1 else nums[i] * d[0])
        res = []
        for i in range(n):
            if i == 0:
                res.append(d[i+1])
            elif i == n - 1:
                res.append(u[i-1])
            else:
                res.append(d[i+1] * u[i-1])
        return res