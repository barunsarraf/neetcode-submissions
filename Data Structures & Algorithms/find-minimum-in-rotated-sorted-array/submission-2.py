"""
[3,4,5,6,1,2]


[1,2,3,4,5,6]

1 < 6 => a[0]

peak: 1: left>curr<right



"""


class Solution:
    def findMin(self, nums: List[int]) -> int:

        def bs(arr,left,right):
            if left<=right:

                mid = left + (right-left)//2

                if mid-1>=0 and mid+1<len(arr) and arr[mid]<arr[mid-1] and arr[mid] < arr[mid+1]:
                    return arr[mid]
                
                if arr[mid]>arr[-1]:
                    return bs(arr,mid+1,right)
                else:
                    return bs(arr,left,mid-1)
            else:
                return arr[left]

        if len(nums)==1:
            return nums[0]

        if nums[0]<nums[-1]:
            return nums[0]
        else:
            return bs(nums,0,len(nums)-1)