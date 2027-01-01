class Solution:
    def firstUniqChar(self, s: str) -> int:
        seen = {}
        for ch in s:
            seen[ch] = seen.get(ch, 0) + 1

        for i in range(0, len(s)):
            if seen.get(s[i]) == 1:
                return i

        return -1
