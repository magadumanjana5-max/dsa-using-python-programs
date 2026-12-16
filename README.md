# Two Sum

The program in [`Two Sum.py`](./Two%20Sum.py) finds the indices of two numbers
in a list whose values add up to the target.

## Example

For `nums = [2, 7, 11, 15]` and `target = 9`, the values `2` and `7` add up to
9, so the program returns their indices: `[0, 1]`.

The solution stores numbers it has already visited in a dictionary. For each
number, it checks whether the complementary value needed to reach the target
has already been seen. This takes O(n) time and O(n) additional space.

## Run

```bash
python "Two Sum.py"
```

Expected output is saved in [`output.txt`](./output.txt):

```text
Input: nums = [2, 7, 11, 15] , target = 9
Output: [0, 1]
```

## Palindrome Number

The program in [`polindrome Number.py`](./polindrome%20Number.py) checks
whether an integer reads the same forward and backward. Negative numbers are
not palindromes. It reverses the digits of a non-negative number and compares
the result with the original number.

The digit-reversal loop takes O(d) time and O(1) additional space, where `d`
is the number of digits.

## Run

```bash
python "polindrome Number.py"
```

Example output:

```text
Input: 121
Output: True
```
