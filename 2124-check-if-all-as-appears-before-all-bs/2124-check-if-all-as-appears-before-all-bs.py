class Solution:
    def checkString(self, s: str) -> bool:
        l=[]
        for i in s:
            l.append(ord(i))
        if sorted(l)==l:
            return True
        return False

        