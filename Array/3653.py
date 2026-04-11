class Solution:
    def xorAfterQueries(self, nums: List[int], queries: List[List[int]]) -> int:
        nums_len =len(nums)
        XOR = 0
        queries_len = len(queries)
        i = 0
        while i < queries_len:
            idx = queries[i][0]
            while idx <= queries[i][1]:
                nums[idx] = (nums[idx] * queries[i][3])% (10**9 + 7)
                idx += queries[i][2]
            i += 1
        for i in nums:
            XOR ^= i
        return XOR