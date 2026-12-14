class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        # we copy each set of consecutive ones into an array
        # only need two arrays, biggest and curr
        # every time we end a new array we destroy the other one if current is larger length. if not we destroy current

        biggest = []
        curr = []
        setCount = 0

        for i in nums:
            if i == 1:
                curr.append(i)
                if len(curr) > len(biggest):
                    biggest = curr
            else:
                curr = []

        return len(biggest)

            

                