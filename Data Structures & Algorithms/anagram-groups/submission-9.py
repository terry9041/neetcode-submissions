import collections
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # m = num of strings
        # n = len of longest string
        res = defaultdict(list)
        for s in strs:
            temp = sorted(s)
            res[tuple(temp)].append(s)
        return [res[key] for key in res]