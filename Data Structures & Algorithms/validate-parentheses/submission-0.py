class Solution:
    def isValid(self, s: str) -> bool:
        opening_stack = []
        for i in range(len(s)):
            if s[i] == "[" or s[i] == "(" or s[i] == "{":
                opening_stack.append(s[i])
            else:
                if not opening_stack:
                    return False
                val = opening_stack.pop()
                if s[i] == ")" and val != "(":
                    return False
                if s[i] == "]" and val != "[":
                    return False
                if s[i] == "}" and val != "{":
                    return False
        if not opening_stack:                     
            return True
        else: 
            return False