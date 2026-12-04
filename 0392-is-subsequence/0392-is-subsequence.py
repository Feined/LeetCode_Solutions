class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        n = len(s)
        m = len(t)
        i = 0
        j = 0
        cnt = 0
        while i<n and j<m:
            if s[i]==t[j]:
                i+=1
                j+=1
                cnt+=1
            else:
                j+=1
        if cnt==n:
            return True
        return False