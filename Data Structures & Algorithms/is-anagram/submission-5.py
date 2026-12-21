class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_dict = {}

        for char in s:
            if char in s_dict:
                s_dict[char] += 1
            else:
                s_dict[char] = 1
        for char in t:
            if char not in s_dict:
                return False
            else:
                s_dict[char] -= 1
        for _, value in s_dict.items():
            if value < 0 or value > 0:
                return False
        
        return True