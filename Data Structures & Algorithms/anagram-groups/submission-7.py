import collections
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hmap = defaultdict(list)
        for s in strs:
            chars = [0] * 26
            for c in s:
                chars[ord(c)-ord('a')] += 1
            hmap[tuple(chars)].append(s)
        return [hmap[key] for key in hmap]