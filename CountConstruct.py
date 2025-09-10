# brute force time complexity - O(n ^ m)
def count_construct(target, wordbank):
    if target == '':
        return 1

    total_count = 0

    for word in wordbank:
        if target.startswith(word):
            num_ways = count_construct(target[len(word):], wordbank)
            total_count += num_ways

    return total_count


#  time complexity - O(n * m)
def count_construct_memo(target, wordbank, memo=None):
    if memo is None:
        memo = {}
    if target in memo:
        return memo[target]
    if target == '':
        return 1

    total_count = 0

    for word in wordbank:
        if target.startswith(word):
            num_ways = count_construct_memo(target[len(word):], wordbank, memo)
            total_count += num_ways

    memo[target] = total_count
    return total_count


if __name__ == '__main__':
    print(count_construct_memo('abcdef', ['ab', 'abc', 'def', 'abcd']))
    print(count_construct_memo('skateboard', ['bo', 'rd', 'ate', 't', 'ska', 'sk', 'boar']))
    print(count_construct_memo('eeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeef', ['e', 'ee', 'eee', 'eeee']))
