class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

        count = Counter(nums)

        freq = list(count.values())

        if any(x > 1 for x in freq):
            return True
        
        return False
        
        