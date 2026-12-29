class Solution:
    def minOperations(self, s: str) -> int:
        count1 = 0
        count2 = 1
        firstch = s[0]
        for i in range(1, len(s)):
            if i % 2 == 0:
                if s[i] != firstch:
                    count1 += 1
                if s[i] == firstch:
                    count2 += 1
            else:
                if s[i] == firstch:
                    count1 += 1
                if s[i] != firstch:
                    count2 += 1
        return min(count1, count2)
