class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        duplicate = 0
        for i in range(len(nums)):
            if nums[i] == val:
                nums[i] = 101
                duplicate += 1
        nums.sort()
        return len(nums) - duplicate