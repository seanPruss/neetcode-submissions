class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operators = ["+", "-", "*", "/"]
        nums_stack = []
        for tok in tokens:
            if tok not in operators:
                nums_stack.append(tok)
            else:
                operand_1 = nums_stack.pop(-2)
                operand_2 = nums_stack.pop(-1)
                nums_stack.append(int(eval(f"{operand_1} {tok} {operand_2}")))
        return int(nums_stack[0])