class Solution:
    def countDominantElements(self, nums):
        # Intuition: edges have one neighbor, middle compares 2x against neighbor sum
        n = len(nums)
        # Single element has no neighbors
        if n == 1:
            return 1
        r = 0
        # Edges: average is the only neighbor
        if nums[1] <= nums[0]:
            r += 1
        if nums[n - 2] <= nums[n - 1]:
            r += 1
        for i in range(1, n - 1):
            # avg <= x  <=>  a + b <= 2x
            if nums[i - 1] + nums[i + 1] <= nums[i] * 2:
                r += 1
        return r