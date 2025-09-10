# brute force time complexity - O(n ^ m)
def can_construct(target, wordbank):
    if target == '':
        return True
    for word in wordbank:
        if target.startswith(word):
            if can_construct(target[len(word):], wordbank):
                return True

    return False


#  time complexity - O(n * m)
def can_construct_memo(target, wordbank, memo=None):
    if memo is None:
        memo = {}
    if target in memo:
        return memo[target]
    if target == '':
        return True
    for word in wordbank:
        if target.startswith(word):
            if can_construct_memo(target[len(word):], wordbank, memo):
                memo[target] = True
                return True
    memo[target] = False
    return False


if __name__ == '__main__':
    print(can_construct_memo('abcdef', ['ab', 'abc', 'def', 'abcd']))
    print(can_construct_memo('skateboard', ['bo', 'rd', 'ate', 't', 'ska', 'sk', 'boar']))
    print(can_construct_memo('eeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeef', ['e', 'ee', 'eee', 'eeee']))
