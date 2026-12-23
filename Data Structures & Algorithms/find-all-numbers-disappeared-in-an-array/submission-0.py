class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        notseen = []
        n = len(nums)
        for i in range(1, n + 1):
            if i not in nums:
                notseen.append(i)
        return notseen
