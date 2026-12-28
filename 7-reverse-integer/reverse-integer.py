class Solution:
    def reverse(self, x: int) -> int:
        INT_MAX = 2**31 - 1  # 2147483647
        INT_MIN = -2**31     # -2147483648
        
        sign = -1 if x < 0 else 1
        x = abs(x)
        rev = 0

        while x > 0:
            digit = x % 10
            x //= 10

            # Check if rev * 10 + digit would exceed 32-bit bounds
            if rev > INT_MAX // 10 or (rev == INT_MAX // 10 and digit > 7):
                return 0
            if sign == -1 and rev == INT_MAX // 10 and digit > 8:
                return 0

            rev = rev * 10 + digit

        return sign * rev
