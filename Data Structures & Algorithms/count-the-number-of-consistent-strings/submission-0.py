class Solution:
    def countConsistentStrings(self, allowed: str, words: List[str]) -> int:
        ans = 0
        for i in range(len(words)):
            for char in words[i]:
                if char not in allowed:
                    break
            else:
                ans += 1
        return ans