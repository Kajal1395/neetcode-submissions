class Solution {
    /**
     * @param {number[]} nums
     * @return {number}
     */
    longestMonotonicSubarray(nums) {
        let longest = 1;
        for (let i = 1; i < nums.length; i++) {
            let increasing = 1;
            let j = i;
            while (j < nums.length && nums[j] > nums[j - 1]) {
                increasing++;
                j++;
            }
            let dec = 1;
            let k = i;
            while (k < nums.length && nums[k] < nums[k - 1]) {
                dec++;
                k++;
            }
            longest = Math.max(longest, Math.max(increasing, dec));
        }
        return longest;
    }
}
