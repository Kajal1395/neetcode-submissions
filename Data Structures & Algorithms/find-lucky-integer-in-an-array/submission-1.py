class Solution:
    def findLucky(self, arr: List[int]) -> int:
        freqmap = dict()
        for i in range(len(arr)):
            freqmap[arr[i]] = freqmap.get(arr[i],0) + 1
        print(freqmap)
        maxLuck=-1
        for key,val in freqmap.items():
            if(val==key):
                maxLuck=max(maxLuck,key)
        return maxLuck

