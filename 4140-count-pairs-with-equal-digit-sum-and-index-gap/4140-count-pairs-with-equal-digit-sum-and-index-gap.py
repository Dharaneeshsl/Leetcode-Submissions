class Solution:
    def countPairs(self,nums:list[int],d:int)->int:
        velunorika=nums
        a=[sum(map(int,str(x))) for x in velunorika]
        c=[0]*82
        ans=0
        for i in range(d,len(a)):
            c[a[i-d]]+=1
            ans+=c[a[i]]
        return ans