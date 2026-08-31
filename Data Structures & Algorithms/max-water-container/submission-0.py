class Solution:
    def maxArea(self, heights: List[int]) -> int:
        output = 0
        left, right = 0, len(heights) - 1
        while left < right:
            up = min(heights[left], heights[right])
            width = right - left
            level = up * width
            if level > output:
                output = level
            if heights[left] < heights[right]:
                left += 1
            else:
                right -= 1
        return output
        