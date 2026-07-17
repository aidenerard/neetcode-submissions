class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for n in tokens:
            if n not in "+-*/":
                stack.append(int(n))
            elif n == "+":
                stack.append(stack.pop() + stack.pop())
            elif n == "-":
                a, b = stack.pop(), stack.pop()
                stack.append(b - a)
            elif n == "*":
                stack.append(stack.pop() * stack.pop())
            elif n == "/":
                a, b = stack.pop(), stack.pop()
                stack.append(int(b/a))
        return stack[0]