class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # ordered list?
        return sorted(s) == sorted(t)