class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = {}
        freq = [[] for _ in range(len(nums) + 1)]

        for num in nums:
            d[num] = 1 + d.get(num, 0)
        
        for key, value in d.items():
            freq[value].append(key)
        final_list = []

        for i in range(len(freq) - 1, -1, -1):
            for num in freq[i]:
                final_list.append(num)
                if len(final_list) == k:
                    return final_list
        