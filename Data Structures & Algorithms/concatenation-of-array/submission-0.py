class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        initial_n = len(nums)
        nums.extend([0] * initial_n)
        for index in range(0, initial_n):
            nums[index + initial_n] = nums[index]
        
        return nums