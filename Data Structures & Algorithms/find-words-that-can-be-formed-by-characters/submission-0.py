class Solution:
    def countCharacters(self, words: List[str], chars: str) -> int:
        total = 0
        charMap = {}
        for char in chars:
            charMap[char] = charMap.get(char, 0) + 1

        for word in words:
            wordMap = {}
            flag = True
            for ch in word:
                wordMap[ch] = wordMap.get(ch, 0) + 1

            for key, val in wordMap.items():
                if charMap.get(key, 0) < val:
                    flag = False
                    break
            if flag:
                total += len(word)

        return total
