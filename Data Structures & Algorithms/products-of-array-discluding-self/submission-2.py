class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        u = []
        d = []
        n = len(nums)
        for i in range(n):
            u.append(nums[i] if i == 0 else nums[i] * u[i-1])
            d.append(nums[n-i-1] if i == 0 else nums[n-i-1] * d[i-1])
        res = []
        for i in range(n):
            if i == 0:
                res.append(d[n-i-2])
            elif i == n - 1:
                res.append(u[i-1])
            else:
                res.append(d[n-i-2] * u[i-1])
        return res
