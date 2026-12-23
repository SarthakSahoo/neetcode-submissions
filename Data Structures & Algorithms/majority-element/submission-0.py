class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        n = len(nums)
        
        freq = {}

        for i in range(n):
            freq[nums[i]] = 1 + freq.get(nums[i], 0)
        
        for key, value in freq.items():
            if value > (n // 2):
                return key