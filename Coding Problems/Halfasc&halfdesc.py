class Solution:
    def customSort(self, arr):
        length=len(arr)
        half=length//2
        first=[]
        second=[]
        for i in range(length):
            if i<half:
                first.append(arr[i])
            else:
                second.append(arr[i])
            
        first.sort()
        second.sort()
        arr[:]=first+second[::-1]
        return arr

obj1=Solution()

print(obj1.customSort([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]))


"""
def customSort(self,arr):
    length=len(arr)
    half=length//2
    arr[:half]=sorted(arr[:half])
    arr[half:]=sorted(arr[half:],reverse=True)
"""