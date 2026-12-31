class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashtable = {}
        # list1 = []
        for i,n in enumerate(nums):
            complement = target - n
            if complement in hashtable:
                return [hashtable[complement],i]
            hashtable[n] = i
