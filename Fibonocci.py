# Here function runs in O(2^n), which becomes slower for larger number
def fib(n):
    if n <= 2:
        return 1
    return fib(n - 1) + fib(n - 2)


# If we use some memoization to avoid calling the function for same requirement again, then we can reduce the time
# With this time complexity becomes O(2n) and Space O(n)
def fib_memo(n, memo={}):
    if n <= 2:
        return 1
    if n in memo:
        return memo[n]
    memo[n] = fib_memo(n - 1, memo) + fib_memo(n - 2, memo)
    return memo[n]


if __name__ == '__main__':
    print(fib_memo(50))
