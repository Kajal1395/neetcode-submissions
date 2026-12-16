class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        n = len(ransomNote)
        m = len(magazine)
        ran = {}
        mag = {}
        for i in range(n):
            ran[ransomNote[i]] = ran.get(ransomNote[i], 0) + 1
        for i in range(m):
            mag[magazine[i]] = mag.get(magazine[i], 0) + 1

        for key, val in ran.items():
            if val > mag.get(key, 0):
                return False

        print(ran, mag)
        return True
