class Solution:
    def isPalindrome(self, s: str) -> bool:
        alphaNumOnlyStr = ''.join(filter(str.isalnum,s)).lower()
        return alphaNumOnlyStr == alphaNumOnlyStr[::-1]