class Solution:
    def isMonotonic(self, nums: List[int]) -> bool:
        is_increasing = nums[0] <= nums[1]
        if is_increasing:
            for i in range(len(nums) - 1):
                if nums[i] > nums[i + 1]:
                    return False
        elif not is_increasing:
            for i in range(len(nums) - 1):
                if nums[i] < nums[i + 1]:
                    return False
        return True