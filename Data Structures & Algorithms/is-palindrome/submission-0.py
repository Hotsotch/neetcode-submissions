class Solution:
    def isPalindrome(self, s: str) -> bool:
        f = s.lower()
        f = "".join(c for c in f if c.isalnum())
        if f[::-1] == f:
            return True
        return False
        