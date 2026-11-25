class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        unique = {}
        for i, n in enumerate(nums):
                unique[n] = i

        for i, n in enumerate(nums):
            rem = target - n
            if rem in unique and unique[rem] != i:
                return [min(i, unique[rem]), max(i,unique[rem])]