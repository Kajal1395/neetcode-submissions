class Solution {
    /**
     * @param {number[]} nums
     * @return {number}
     */
    maxAscendingSum(nums) {
        let n = nums.length;
        let maxSum = nums[0];
        for (let i = 0; i < n; i++) {
            let ind = i + 1;
            let sum = nums[i];
            while (ind < n && nums[ind] > nums[ind - 1]) {
                sum += nums[ind];

                ind++;
            }
            maxSum = Math.max(sum, maxSum);
        }
        return maxSum;
    }
}
