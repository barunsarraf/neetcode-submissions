class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        current_list = set(nums)
        max_count = 0


        for ele in current_list:
            current_ele = ele
            count=0

            if not current_ele-1 in current_list:
                while current_ele in current_list:
                    current_ele+=1
                    count+=1


                max_count = max(count,max_count)
        return max_count