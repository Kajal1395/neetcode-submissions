class Solution:
    def longestPalindrome(self, s: str) -> int:
        freqmap = {}
        for ch in s:
            freqmap[ch] = freqmap.get(ch, 0) + 1
        print(freqmap)
        len = 0
        oddfr = False
        for key, val in freqmap.items():
            if val % 2 == 0:
                len += val
            else:
                len += freqmap.get(key) - 1
                oddfr = True
        if oddfr:
            len += 1
        return len
