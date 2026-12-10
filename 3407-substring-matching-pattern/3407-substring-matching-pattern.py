class Solution:
    def hasMatch(self, s: str, p: str) -> bool:
        a,b=p.split('*')
        for i in range(len(s)+1):
            if s.startswith(a,i) and b in s[i + len(a):]:
                return True
        return False
