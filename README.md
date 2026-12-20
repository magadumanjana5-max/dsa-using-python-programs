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

## Add Two Numbers

The program in [`Add Two Numbers.py`](./Add%20Two%20Numbers.py) adds two
non-negative integers represented by linked lists. Each node stores one digit,
with the least significant digit first. For example, `[2, 4, 3]` represents
342.

The solution walks through both lists one digit at a time, adds the digits and
any carry, and appends the resulting digit to a new linked list. If one list
ends first, its remaining digits are treated as zero. The loop continues while
either list has digits or a final carry remains.

The algorithm takes O(max(m, n)) time and uses O(max(m, n)) additional space
for the result, where `m` and `n` are the lengths of the input lists.

## Run

```bash
python "Add Two Numbers.py"
```

Example output:

```text
Input: l1 = [2, 4, 3], l2 = [5, 6, 4]
Output: [7, 0, 8]
```

## Valid Parentheses

The program in [`Valid Parentheses.py`](./Valid%20Parentheses.py) checks
whether opening and closing parentheses, braces, and brackets are correctly
matched and nested. It uses a stack to track opening brackets and rejects a
closing bracket when it does not match the most recent opening bracket.

The algorithm takes O(n) time and O(n) additional space, where `n` is the
length of the input string.

## Run

```bash
python "Valid Parentheses.py"
```

Example output:

```text
Input: ()[]{}
Output: True
```
