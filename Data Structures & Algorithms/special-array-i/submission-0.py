class Solution:
    def isArraySpecial(self, nums: List[int]) -> bool:
        flag = False
        if len(nums) == 1:
            return True
        for i in range(0, len(nums) - 1):
            if (nums[i] % 2 == 0 and nums[i + 1] % 2 != 0) or (
                nums[i] % 2 != 0 and nums[i + 1] % 2 == 0
            ):
                flag = True
            else:
                flag = False
                break
        return flag
