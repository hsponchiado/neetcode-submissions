class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        close_brackets = {")" : "(", "]" : "[", "}" : "{"}

        for c in s:
            if c in close_brackets:
                if stack and stack[-1] == close_brackets[c]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(c)

        if len(stack) == 0:
            return True
        else:
            return False