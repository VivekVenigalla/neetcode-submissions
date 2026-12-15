class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # use a dictionary!
        # convert nums into a dictionary
        # key is the actual number and value can be arbitrary
        dictionary = {}
        for i in range(len(nums)):
            dictionary[nums[i]] = i
        
        for i in range(len(nums)):
            check = target - nums[i]
            if dictionary.get(check) != None and dictionary.get(check) != i:
                return [i, dictionary.get(check)]
