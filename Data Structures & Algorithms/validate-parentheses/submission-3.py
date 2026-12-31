class Solution:
    def isValid(self, s: str) -> bool:
        n = len(s)
        L = 0
        R = n-1
        def get_closer(char):
            match char:
                case "(":
                    return ")"
                case "[":
                    return "]"
                case "{":
                    return "}"
                case _:
                    return None
        stack = []
        for char in s:
            if char == "(" or char == "[" or char == "{":
                stack.append(get_closer(char))
            else:
                if len(stack) == 0:
                    return False
                newest = stack.pop()
                if newest != char:
                    return False
        return True if len(stack) == 0 else False