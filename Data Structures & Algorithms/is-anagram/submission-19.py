class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        d = {}
        p = {}
        for c in s:
            d[c] = d.get(c, 0) + 1
        for n in t:
            p[n] = p.get(n, 0) + 1
        
        if d == p:
            return True
        else:
            return False