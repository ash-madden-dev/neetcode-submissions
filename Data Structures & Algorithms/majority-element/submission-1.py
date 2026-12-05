class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        else:
            nums_hash_map = {}
            for num in nums:
                if num in nums_hash_map:
                    nums_hash_map[num] += 1
                    if nums_hash_map[num] > len(nums) / 2:
                        return num
                else:
                    nums_hash_map[num] = 1
