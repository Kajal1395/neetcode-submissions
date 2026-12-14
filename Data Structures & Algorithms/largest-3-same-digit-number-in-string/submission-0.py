class Solution:
    def largestGoodInteger(self, nums: str) -> str:
        ans = ""
        for i in range(len(nums) - 2):
            if nums[i] == nums[i + 1] and nums[i + 1] == nums[i + 2]:
                ans = max(nums[i] * 3, ans)
        return ans
