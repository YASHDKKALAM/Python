class Solution:
    def addOne(self,arr):
        length=len(arr)
        for i in range(length-1,-1,-1):
            if arr[i]<9:
                arr[i]+=1
                return arr
            else:
                arr[i]=0
        arr.insert(0,1)
        return arr



obj1=Solution()
print(obj1.addOne([1,2,3,4]))