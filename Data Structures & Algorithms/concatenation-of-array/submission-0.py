class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        # initialize ans array
        # iterate through nums array twice

        ans = [0] * (len(nums) * 2)
        for i in range(len(nums)):
            # put value in original place, and original place + len(nums)
            ans[i] = nums[i]
            ans[i + len(nums)] = nums[i]

        return ans

        