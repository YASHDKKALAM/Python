from typing import List

class Solution:
    def zigZag(self, arr: List[int]) -> None:
        # code here
        for i in range(len(arr)-1):
            if (i % 2 == 1 and arr[i] < arr[i+1]) or ( i%2==0 and arr[i]>arr[i+1]) :
                arr[i], arr[i+1] = arr[i+1], arr[i]
        print(arr)
            
    


obj1=Solution()
obj1.zigZag([4, 3, 7, 8, 6, 2, 1])

4, 3, 7, 8, 6, 2, 1
# < > < > < >
# 0 1 2 3 4 5