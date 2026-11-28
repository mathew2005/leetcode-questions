from collections import Counter
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2): return False
        l = 0
        r = len(s1)
        s1_map = Counter(s1)
        while r <= len(s2):
            s2_map = Counter(s2[l:r])
            if s1_map == s2_map: return True
            r += 1
            l += 1
        return False