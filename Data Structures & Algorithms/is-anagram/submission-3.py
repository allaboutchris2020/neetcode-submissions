class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        scount=collections.Counter(s)
        tcount=collections.Counter(t)
        if scount == tcount:
            return True
        else:
            return False
