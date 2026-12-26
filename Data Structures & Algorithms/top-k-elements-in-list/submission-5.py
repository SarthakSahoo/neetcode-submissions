class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = {}

        for num in nums:
            d[num] = 1 + d.get(num, 0)
        
        sorted_d = dict(sorted(d.items(), key = lambda k: k[1], reverse = True))

        final_list = []

        for key, value in sorted_d.items():
            if k == 0:
                break
            final_list.append(key)
            k -= 1
        
        return final_list