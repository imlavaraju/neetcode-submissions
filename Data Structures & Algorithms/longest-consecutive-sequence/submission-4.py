class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums.sort()
        dup = list(set(nums))
        if len(nums) == 0 :
            return 0
        elif len(nums) == 1:
            return 1
        
        count = 1
        prevcount = 1
        for i in range(1,len(nums)):
            if nums[i] - (nums[i-1] +1)  == 0:
                count +=1
            elif nums[i] == nums[i-1]:
                continue
            else :
                if prevcount < count:
                    prevcount = count
                    count = 1
                else:
                    count =1

                
        return count if count > prevcount else prevcount

        