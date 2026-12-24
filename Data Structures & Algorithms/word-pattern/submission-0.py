class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        word = s.split()
        if len(pattern) != len(word):
            return False

        wdmap = {}
        chmap = {}

        for wd, ch in zip(word, pattern):
            if wd in wdmap and wdmap[wd] != ch:
                return False
            if ch in chmap and chmap[ch] != wd:
                return False

            wdmap[wd] = ch
            chmap[ch] = wd
        return True
