# class Solution:
#     def maxArea(self, heights: List[int]) -> int:
class Solution:
    def maxArea(self, height: List[int]) -> int:

        left = 0
        right = len(height) - 1

        max_area = 0

        while left < right:

            # Calculate width
            width = right - left

            # Find the shorter bar
            h = min(height[left], height[right])

            # Calculate area
            area = width * h

            # Update maximum area
            max_area = max(max_area, area)

            # Move the shorter bar
            if height[left] < height[right]:
                left += 1
            else:
                right -= 1

        return max_area
