class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = {}

        for num in nums:
            d[num] = d.get(num,0)+1

        return [ k[0] for k in sorted(list(d.items()),key=lambda x:x[1],reverse=True)[:k]]