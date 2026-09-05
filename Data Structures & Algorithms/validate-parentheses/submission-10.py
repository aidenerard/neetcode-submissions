class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) % 2 != 0:
            return False
        stack = []
        for c in s:
            if c in "([{":
                stack.append(c)
            else:
                if stack:
                    val = stack.pop()
                    if val == "(" and c != ")":
                        return False
                    elif val == "[" and c != "]":
                        return False
                    elif val == "{" and c != "}":
                        return False
                else:
                    return False
        return len(stack) == 0