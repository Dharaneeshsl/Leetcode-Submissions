class Solution:
    def decodeString(self,s:str)->str:
        st=[]
        for c in s:
            if c!=']':
                st.append(c)
            else:
                t=""
                while st[-1]!='[':
                    t=st.pop()+t
                st.pop()
                n=""
                while st and st[-1].isdigit():
                    n=st.pop()+n
                st.append(t*int(n))
        return "".join(st)