class Solution:
    def secondHighest(self, s: str) -> int:
        digits = set()

        for char in s:
            if char.isdigit():
                digits.add(int(char))

        digits = sorted(digits, reverse=True)

        if len(digits) < 2:
            return -1

        return digits[1]