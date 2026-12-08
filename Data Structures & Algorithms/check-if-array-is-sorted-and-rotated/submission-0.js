class Solution {
    /**
     * @param {number[]} nums
     * @return {boolean}
     */
    check(nums) {
        let x = 0;
        let n = nums.length;
        for (let i = 0; i < n - 1; i++) {
            if (nums[i] > nums[i + 1]) {
                x++;
            }
        }
        if (nums[n - 1] > nums[0]) {
            x++;
        }
        return x <= 1;
    }
}
