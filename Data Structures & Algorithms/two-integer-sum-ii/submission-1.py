class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        n=len(numbers)
        l,r=0,n-1
        while l < r:
            if numbers[l]+numbers[r] < target:
                l=l+1
            if numbers[l]+numbers[r] > target:
                r=r-1
            if numbers[l]+numbers[r] == target:
                return [l+1,r+1]
        return []
            
            
        # seen={}
        # n=len(numbers)
        # for i in range(n):
        #     remain = target - numbers[i]
        #     if remain in seen:
        #         return [seen[remain],i+1]
        #     seen[numbers[i]]=i+1
        # return []
        
        