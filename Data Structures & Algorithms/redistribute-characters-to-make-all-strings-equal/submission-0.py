class Solution:
    def makeEqual(self, words: List[str]) -> bool:
        fremap = {}
        n = len(words)
        sen = ",".join(words).replace(",", "")
        for ch in sen:
            fremap[ch] = fremap.get(ch, 0) + 1
        for key, val in fremap.items():
            if val % n != 0:
                return False
        return True
