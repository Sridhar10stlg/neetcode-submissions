class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []
        for each in operations:
            if each == "+":
                stack.append(stack[-1] + stack[-2])
            elif each == "D":
                stack.append(2 * stack[-1])
            elif each == "C":
                stack.pop()
            else:
                stack.append(int(each))
        return sum(stack)