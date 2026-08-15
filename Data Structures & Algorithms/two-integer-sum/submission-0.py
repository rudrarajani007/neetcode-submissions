class Solution:
    def twoSum(self,nums,target):
        n=len(nums)
        hashmap={}
        for i in range(n):
            difference=target-nums[i]
            if difference in hashmap:
                return[hashmap[difference],i]

            hashmap[nums[i]]=i



        