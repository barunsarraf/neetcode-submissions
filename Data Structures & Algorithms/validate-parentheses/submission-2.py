class Solution:
    def isValid(self, s: str) -> bool:
        tag_bracket = {'[':']', '{':'}','(':')'}
        stack = []

        for i in range(len(s)):
            curr_bracket = s[i]
            if curr_bracket in tag_bracket.keys():
                stack.append(curr_bracket)
            else:
                if stack:
                    open_bracket = stack.pop()
                    close_bracket = curr_bracket
                    expected_bracket = tag_bracket[open_bracket]
                    if not expected_bracket==close_bracket:
                        return False
                else:
                    return False
        if len(stack):
            return False
        else:
            return True
