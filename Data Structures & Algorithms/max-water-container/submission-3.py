class Solution:
    def maxArea(self, heights: List[int]) -> int:
        start = 0
        end = len(heights)-1

        max_water = 0

        while start<end:
            current_max =min(heights[start],heights[end]) * (end-start)
            if heights[start]<heights[end]:
                start+=1
            else:
                end-=1
            max_water = max(max_water,current_max)
        return max_water