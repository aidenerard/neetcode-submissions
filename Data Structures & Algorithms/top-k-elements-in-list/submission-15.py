class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = {}
        for n in nums:
            d[n] = d.get(n, 0) + 1
        # {1: 1, 2: 2, 3: 3}
        out = []
        while k > 0:
            high = -1001
            c = 0
            for num, count in d.items():
                if count > high:
                    high = count
                    c = num
            out.append(c)
            d.pop(c)
            k -= 1
        return out