class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        result = []
        d = dict()

        for new_str in strs:
            sorted_new_str = "".join(sorted(new_str))
            if sorted_new_str in d:
                d[sorted_new_str].append(new_str)
            else:
                d[sorted_new_str] = [new_str]

        return(list(d.values()))

