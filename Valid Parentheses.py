class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        brackets = {
            ')': '(',
            '}': '{',
            ']': '['
        }

        for char in s:
            if char in brackets:
                if stack and stack[-1] == brackets[char]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(char)

        return len(stack) == 0


if __name__ == "__main__":
    s = "()[]{}"
    solution = Solution()
    result = solution.isValid(s)

    print('Input: s =', repr(s))
    print("Output:", result)

    # Example output:
    # Input: s = '()[]{}'
    # Output: True
