class Solution:
    def maxScore(self, s: str) -> int:
        n = len(s)
        maxc = 0
        for i in range(0, len(s) - 1):
            str1 = s[0 : i + 1]
            str2 = s[i + 1 : n + 1]
            print(str1.count("0"))
            maxc = max(str1.count("0") + str2.count("1"), maxc)

        return maxc
