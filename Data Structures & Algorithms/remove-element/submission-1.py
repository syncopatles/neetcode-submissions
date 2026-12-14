class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        # What I'm thinking is we want to aim for o(n)
        # as we iterate 
            # if current position is target value we replace the value at that index of the array with a dummy value let's say zero
             # else if current position is non dummy value we add it to a new array then we return the The length of the non dummy array


        """
        NOTE: I would not have been able to think of the two pointer solution. once i do more pointer work i think i will be able to
        nonTarget = []

        for i in range(len(nums)):
            if nums[i] != val:
                nonTarget.append(nums[i])
                nums[i] = 0

        nums = nonTarget.copy()
        print(nonTarget)

        return len(nonTarget)
        """
        k = 0

        for i in range(len(nums)):
            if nums[i] != val:
                nums[k] = nums[i]
                k += 1

        return k
