class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        # sort nums
        nums.sort()
        streak = 0
        current = nums[0]
        returnValue = 0
        i = 0
        while i < len(nums):
            #if the consecttive number is not found
            if current != nums[i]:
                current = nums[i]
                streak = 0
            # skip over repeated values
            while i < len(nums) and nums[i] == current:
                i += 1

            # increment streak(if reset it will always be 1)
            # increment curr of what should come next
            streak += 1
            current += 1
            returnValue = max(returnValue, streak)
        return returnValue

        