class Solution:
    def calPoints(self, operations: List[str]) -> int:
        """
        An integer x: Record a new score of x.

        '+': Record a new score that is the sum of the previous two scores.

        'D': Record a new score that is the double of the previous score.

        'C': Invalidate the previous score, removing it from the record.
"""
        score = []

        for op in operations:
            if op == '+':
                score.append(score[-1] + score[-2])
            elif op == 'D':
                score.append(score[-1] * 2)
            elif op == 'C':
                score.pop(-1)
            else:
                score.append(int(op))

        return sum(score)
        """
        
        stack = []
        for op in operations:
            if op == "+":
                stack.append(stack[-1] + stack[-2])
            elif op == "D":
                stack.append(2 * stack[-1])
            elif op == "C":
                stack.pop()
            else:
                stack.append(int(op))
        return sum(stack)
        """