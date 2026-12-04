class Solution:
    def isPalindrome(self, s: str) -> bool:
        length=len(s)
        mid=int(length/2)
        i=0
        j=length-1
        while i<j:
            if not s[i].isalnum():
                i+=1
            elif not s[j].isalnum():
                j-=1
            elif s[i].lower()!=s[j].lower():
                return False
            else:
                i+=1
                j-=1

        return True