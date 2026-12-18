class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = dict();
        for i in range(len(nums)):
            n = nums[i]
            if n in hashmap:
                return [hashmap[n], i];
            hashmap[target-n] = i

