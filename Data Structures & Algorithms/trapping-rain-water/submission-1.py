class Solution:
    def trap(self, height: List[int]) -> int:
        l = 0
        r = len(height) - 1
        maxL = 0
        maxR = 0
        out = 0
        while l <= r:
            if height[l] > maxL:
                maxL = height[l]
            if height[r] > maxR:
                maxR = height[r]
            if maxL < maxR:
                out += maxL - height[l]
                l += 1
            else:
                out += maxR - height[r]
                r -= 1
        return out
        