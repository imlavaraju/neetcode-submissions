class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numset = set(nums)
        longest = 0
        for n in nums:
            if (n-1) not in numset:
                length = 0
                while (n+length) in numset:
                    length+=1
                    longest = max(length,longest)
        return longest



        # if len(nums) == 0 :
        #     return 0
        # elif len(nums) == 1:
        #     return 1
        # nums.sort()
        # count = 1
        # prevcount = 1
        # for i in range(1,len(nums)):
        #     if nums[i] - (nums[i-1] +1)  == 0:
        #         count +=1
        #     elif nums[i] == nums[i-1]:
        #         continue
        #     else :
        #         if prevcount < count:
        #             prevcount = count
        #             count = 1
        #         else:
        #             count =1

                
        # return count if count > prevcount else prevcount

        