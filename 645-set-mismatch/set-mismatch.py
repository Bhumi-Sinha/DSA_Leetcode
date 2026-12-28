class Solution:
    def findErrorNums(self, nums: list[int]) -> list[int]:
        duplicate = -1
        
        for val in nums:
            idx = abs(val) - 1
            if nums[idx] < 0:
                duplicate = abs(val)
            else:
                nums[idx] = -nums[idx]

        missing = -1
        for i, val in enumerate(nums):
            if val > 0:
                missing = i + 1
                break

        return [duplicate, missing]
