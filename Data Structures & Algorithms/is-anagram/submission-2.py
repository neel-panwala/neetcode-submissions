class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s = s.lower()
        t = t.lower()
        x = "".join(sorted(s))
        y = "".join(sorted(t))
        if x == y:
            return True
        else:
            return False