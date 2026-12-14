"""
c = 3

zxyzxyz
0123456
------*

curr - (old_z+1) +1

3-(0+1)+1=>3
4-(1+1)+1=>3
5-(2+1)+1=>3
6-(3+1)+1=>3

update in dict
z 3
x 4
y 5

pwwkew
012345

c = 4

2-(1+1)+1=>1


p 0
w 2
k 3
e 4



"""
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        index_map = dict()
        counter = 0
        start = 0

        for end in range(len(s)):
            ch = s[end]
            if ch in index_map:
                start = max(start, index_map[ch]+1)


            counter = max(counter,end-start+1 )
            index_map[ch] = end

        return counter





        