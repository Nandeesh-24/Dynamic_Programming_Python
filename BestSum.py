# brute force time complexity - O(n ^ m)
def best_sum(target_sum, numbers):
    if target_sum == 0:
        return []
    if target_sum < 0:
        return None
    best_combination = None
    for num in numbers:
        remainder = target_sum - num
        remainder_combinations = best_sum(remainder, numbers)

        if remainder_combinations is not None:
            remainder_combinations = remainder_combinations + [num]
            if best_combination is None or len(remainder_combinations) < len(best_combination):
                best_combination = remainder_combinations

    return best_combination


#  time complexity - O(n * m)
def best_sum_memo(target_sum, numbers, memo=None):
    if memo is None:
        memo = {}
    if target_sum in memo:
        return memo[target_sum]
    if target_sum == 0:
        return []
    if target_sum < 0:
        return None
    best_combination = None
    for num in numbers:
        remainder = target_sum - num
        remainder_combinations = best_sum_memo(remainder, numbers, memo)

        if remainder_combinations is not None:
            remainder_combinations = remainder_combinations + [num]
            if best_combination is None or len(remainder_combinations) < len(best_combination):
                best_combination = remainder_combinations

    memo[target_sum] = best_combination
    return memo[target_sum]


if __name__ == '__main__':
    print(best_sum_memo(7, [2, 3]))
    print(best_sum_memo(7, [2, 4]))
    print(best_sum_memo(300, [7, 14]))
