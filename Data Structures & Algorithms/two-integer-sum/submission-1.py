class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        remaining_sum= dict()
        for i,curr_ele in enumerate(nums):
            if curr_ele in remaining_sum:
                return [remaining_sum[curr_ele],i]
            remaining_sum[target-curr_ele] = i
        return [-1,-1]