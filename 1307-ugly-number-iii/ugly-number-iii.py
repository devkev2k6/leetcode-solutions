class Solution:
    import math
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        def count(x):
            ab = a * b // math.gcd(a, b)
            ac = a * c // math.gcd(a, c)
            bc = b * c // math.gcd(b, c)
            abc = ab * c // math.gcd(ab, c)
            return x // a + x // b + x // c - x // ab - x // ac - x // bc + x // abc
 
        left, right = 1, 2 * 10 ** 9
        while left < right:
            mid = (left + right) // 2
            if count(mid) < n:
                left = mid + 1
            else:
                right = mid
        return left
        