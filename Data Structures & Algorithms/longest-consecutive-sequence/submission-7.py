class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0

        d = {}
        for n in nums:
            d[n] = 1
        # {2: 4, 20: 1, 4: 2, 10: 1, 3: 3, 4: 2, 5: 1}
        for num in d.keys():
            if num - 1 not in d:
                i = 1
                while num + i in d:
                    d[num] += 1
                    i += 1
        return max(d.values())
