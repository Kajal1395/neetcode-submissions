class Solution:
    def numIdenticalPairs(self, nums: List[int]) -> int:
        seen = {}
        count = 0
        for n in nums:
            count += seen.get(n, 0)
            seen[n] = seen.get(n, 0) + 1
        return count
