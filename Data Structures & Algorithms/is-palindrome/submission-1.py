class Solution:
    def isPalindrome(self, s: str) -> bool:
        fs="".join(c for c in s if c.isalnum()).lower()
        left = 0
        right = len(fs) -1
        print(fs)
        while left <right :
            if fs[left] != fs[right]:
                return False
            left+=1
            right-=1
        return True
            

        