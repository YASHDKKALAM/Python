class Solution:
    def removechar(self,s:str)->str:
        res=""
        for chr in s:
            if chr.isalpha():
                res=res+chr

        return res





obj1=Solution()
print(obj1.removechar("y2#uasn"))