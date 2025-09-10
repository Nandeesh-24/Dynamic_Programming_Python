# brute force method , O(2 ^ m+n)
def grid_traveller(m, n):
    if m == 1 and n == 1:
        return 1
    if m == 0 or n == 0:
        return 0
    return grid_traveller(m - 1, n) + grid_traveller(m, n - 1)


# using memo, O(m*n)
def grid_traveller_memo(m, n, memo={}):
    if m == 1 and n == 1:
        return 1
    if m == 0 or n == 0:
        return 0
    if (m, n) in memo:
        return memo[(m, n)]
    memo[(m, n)] = grid_traveller_memo(m - 1, n, memo) + grid_traveller_memo(m, n - 1, memo)
    return memo[(m, n)]


if __name__ == '__main__':
    print(grid_traveller_memo(1, 1))
    print(grid_traveller_memo(2, 3))
    print(grid_traveller_memo(3, 2))
    print(grid_traveller_memo(3, 3))
    print(grid_traveller_memo(18, 18))
