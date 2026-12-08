class Solution:
    def divideArray(self, nums: List[int]) -> bool:
        freqmap = dict()
        n = len(nums) // 2
        pairs = 0
        for i in range(len(nums)):
            freqmap[nums[i]] = freqmap.get(nums[i], 0) + 1
        for key, val in freqmap.items():
            if val % 2 == 0:
                pairs += val // 2
            else:
                return False

        print(freqmap)
        return pairs == n
