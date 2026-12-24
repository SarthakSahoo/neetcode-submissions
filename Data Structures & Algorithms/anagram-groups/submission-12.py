class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        def construct_dict_key(s):
            l = [0] * 26
            for char in s:
                index = ord(char) - ord('a')
                l[index] += 1
            return tuple(l)
        res = defaultdict(list)
        for s in strs:
            res[construct_dict_key(s)].append(s)
        return list(res.values())
