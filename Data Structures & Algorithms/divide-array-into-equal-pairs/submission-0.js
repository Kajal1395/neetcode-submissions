class Solution {
    /**
     * @param {number[]} nums
     * @return {boolean}
     */
    divideArray(nums) {
        let freqmap = new Map();
        let n = Math.floor(nums.length / 2);
        for (let i = 0; i < nums.length; i++) {
            freqmap.set(nums[i], (freqmap.get(nums[i]) || 0) + 1);
        }
        let pairs = 0;
        for (let [key, count] of freqmap) {
            if (count % 2 === 0) {
                pairs += Math.floor(count / 2);
            } else {
                return false;
            }
        }
        return pairs === n;
    }
}
