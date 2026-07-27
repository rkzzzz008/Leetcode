class Solution:
    def isPalindrome(self, x: int) -> bool:
        x=str(x)
        reverse = ""
        for i in x:
            reverse = i + reverse
        if x == reverse:
            return True
        else:
            return False
        