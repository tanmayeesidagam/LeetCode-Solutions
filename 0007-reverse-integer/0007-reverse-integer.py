class Solution:
    def reverse(self, x):
        sign = 1

        if x < 0:
            sign = -1

        x = abs(x)
        rev = 0

        limit = 2**31 if sign == -1 else 2**31 - 1

        while x > 0:
            digit = x % 10
            x = x // 10

            if rev > (limit - digit) // 10:
                return 0

            rev = rev * 10 + digit

        return rev * sign

    