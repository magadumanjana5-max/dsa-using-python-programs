class Solution:
    def romanToInt(self, s: str) -> int:
        values = {
            'I': 1,
            'V': 5,
            'X': 10,
            'L': 50,
            'C': 100,
            'D': 500,
            'M': 1000
        }

        total = 0

        for i in range(len(s)):
            if i + 1 < len(s) and values[s[i]] < values[s[i + 1]]:
                total -= values[s[i]]
            else:
                total += values[s[i]]

        return total


if __name__ == "__main__":=
    s = "MCMXCIV"
    solution = Solution()
    result = solution.romanToInt(s)

    print('Input: s =', repr(s))
    print("Output:", result)

    # Example output:
    # Input: s = 'MCMXCIV'
    # Output: 1994
