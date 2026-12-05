class Solution:
    def countPrimes(self, n: int) -> int:

        if n <= 2:
            return 0

        is_prime: list[bool] = [True for _ in range(n)]
        is_prime[0] = is_prime[1] = False

        i = 2
        while i * i <= n - 1:
            if is_prime[i]:
                j = 2 * i
                while j < n:
                    is_prime[j] = False
                    j += i
            i += 1

        count = 0
        for i in range(2, len(is_prime)):
            if is_prime[i]:
                count += 1

        return count