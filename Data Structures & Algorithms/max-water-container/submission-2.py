class Solution:
    def maxArea(self, heights: List[int]) -> int:
        res = 0
        # for i in range(len(heights)):
            # for j in range(i + 1, len(heights)):
            #     res = max(res, min(heights[i], heights[j]) * (j - i))
        l,r=0,len(heights)-1
        while l < r:
            area = min(heights[l],heights[r]) * (r-l)
            res = max(res,area)
            if heights[l] > heights[r]:
                r-=1
            else:
                l+=1
        return res



                

        return res