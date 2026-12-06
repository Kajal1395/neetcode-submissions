class Solution {
    /**
     * @param {number[][]} grid
     * @return {number[]}
     */
    findMissingAndRepeatedValues(grid) {
        let n = grid.length;
        let freq = new Array(n * n + 1).fill(0);

        // Count frequency of each number
        for (let row of grid) {
            for (let num of row) {
                freq[num]++;
            }
        }

        let repeated = -1;
        let missing = -1;

        // Find repeated and missing numbers
        for (let i = 1; i <= n * n; i++) {
            if (freq[i] === 2) {
                repeated = i;
            } else if (freq[i] === 0) {
                missing = i;
            }
        }

        return [repeated, missing];
    }
}
