import collections
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # m = num of strings
        # n = len of longest string
        # TC: O(m * nlogn)
        # SC: O(m * n)
        # res = defaultdict(list)
        # for s in strs:
        #     temp = sorted(s)
        #     res[tuple(temp)].append(s)
        # return [res[key] for key in res]

        # TC: O(m * n)
        # SC: O(m * n)
        res = defaultdict(list)
        for s in strs:
            count = [0] * 26
            for c in s:
                count[ord(c)-ord('a')] += 1
            res[tuple(count)].append(s)
        return [res[key] for key in res]