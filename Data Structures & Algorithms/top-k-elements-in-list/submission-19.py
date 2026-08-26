class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        buckets = []
        for n in range(len(nums) + 1):
            buckets.append([])
        d = {}
        for n in nums:
            d[n] = d.get(n, 0) + 1
        # {7:2}
        for num, count in d.items():
            buckets[count].append(num)
        out = []
        while k > 0:
            if buckets[-1]:
                out.append(buckets[-1].pop())
                k -= 1
            else:
                buckets.pop()
        return out