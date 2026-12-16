class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            return False

        original = x
        reverse = 0

        while x > 0:
            digit = x % 10
            reverse = reverse * 10 + digit
            x //= 10

        return original == reverse


if __name__ == "__main__":
    number = 121
    solution = Solution()

    print("Input:", number)
    print("Output:", solution.isPalindrome(number))
