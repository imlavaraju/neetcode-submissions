class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        seen={}
        n=len(numbers)
        for i in range(n):
            remain = target - numbers[i]
            if remain in seen:
                return [seen[remain],i+1]
            seen[numbers[i]]=i+1
        return []
        
        