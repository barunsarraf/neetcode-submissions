class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        if not nums:
            return []

        temp_arr = [nums[0]]

        for i in range(1,len(nums)):
            new_ele = temp_arr[i-1] * nums[i]
            temp_arr.append(new_ele)

        right_prod = 1

        for i in range(len(nums)-1,-1,-1):
            if i-1>=0:
                curr = temp_arr[i-1] * right_prod
            else:
                curr = right_prod
            temp_arr[i]= curr
            right_prod*=nums[i]
        return temp_arr
