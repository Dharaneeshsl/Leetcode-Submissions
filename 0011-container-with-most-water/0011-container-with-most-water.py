class Solution:
    def maxArea(self, height: List[int]) -> int:
        max_area=0
        n=len(height)-1
        left=0
        right=n
        while(left<right):
            area=min(height[left],height[right])*(right-left)
            max_area=max(area,max_area)
            if height[left]<height[right]:
                left+=1
            else:
                right-=1
        return max_area
            
            



        