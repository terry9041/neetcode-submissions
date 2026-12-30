import collections
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # m = no of strings
        # n = len of longest string
        # TC: O(m*n)
        # SC: O(m*n)
        hmap = defaultdict(list)
        for s in strs:
            count = [0] * 26
            for c in s:
                count[ord(c)-ord('a')] += 1
            hmap[tuple(count)].append(s)
        return [hmap[key] for key in hmap]