class Solution:
    def maxArea(self, heights: List[int]) -> int:
        area = 0
        l= 0 
        r = len(heights) -1
        while l < r:
            val1 = abs(heights[l] - l)
            val2 = abs(heights[r] - r)
            m = min(heights[l], heights[r])
            curArea = m * (abs(r - l))
            if curArea > area:
                area = curArea
            elif heights[l] < heights[r]:
                l+= 1
            else:
                r-= 1
        return area


            