class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        index_freq = {}

        for index in range(len(nums)):
            rem = target - nums[index]
            if rem in index_freq:
                return [index_freq[rem], index]
            index_freq[nums[index]] = index
            