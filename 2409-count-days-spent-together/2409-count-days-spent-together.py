class Solution:
    def countDaysTogether(self,arriveAlice:str,leaveAlice:str,arriveBob:str,leaveBob:str)->int:
        days=[31,28,31,30,31,30,31,31,30,31,30,31]
        def convert(s):
            m,d=map(int,s.split('-'))
            return sum(days[:m-1])+d
        start=max(convert(arriveAlice),convert(arriveBob))
        end=min(convert(leaveAlice),convert(leaveBob))
        return max(0,end-start+1)