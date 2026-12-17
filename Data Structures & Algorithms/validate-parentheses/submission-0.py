class Solution:
    def isValid(self, s: str) -> bool:
        validPairs = [['(', ')'], ['[', ']'], ['{', '}']]
        stack = []
        for char in s:
            if not stack:
                stack.append(char)
            elif [stack[len(stack) - 1], char] in validPairs:
                stack.pop()
            elif char in [')', ']', '}']:
                return False
            else: # opening parantheses
                stack.append(char)


        if not stack:
            return True
        
        return False