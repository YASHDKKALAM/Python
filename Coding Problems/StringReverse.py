class Solution:
    def reverseString(self,str):
        freq=[0]*26
        for ch in str:
            freq[ord(ch)-ord('a')]+=1
            """
            freq[0,1,2,3,4,5,....25]

            freq[1]
            freq[b-a]
            freq[98-97]=1
            """

        result=[]
        for i in range(25,-1,-1):
            result.append(chr(i+ord('a'))*freq[i])
            print(result)
        return "".join(result)






obj1=Solution()
print(obj1.reverseString("abcd"))