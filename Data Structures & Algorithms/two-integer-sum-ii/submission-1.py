class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # two pointers
        # one pointer is on the beginning while the other is at the end
        # check if the two are equal to target
        # if sum is less than target move left forward
        left = 0
        right = len(numbers) - 1
        while (left < right):
            if numbers[left] + numbers[right] == target:
                return [left + 1, right + 1]
            elif numbers[left] + numbers[right] < target:
                left += 1
            else:
                right -= 1
