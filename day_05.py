def is_nice(s: str) -> bool:
    vowels = sum(1 for ch in s if ch in 'aeiou')
    if vowels < 3:
        return False

    has_double = any(s[i] == s[i+1] for i in range(len(s)-1))
    if not has_double:
        return False

    forbidden = ['ab', 'cd', 'pq', 'xy']
    if any(f in s for f in forbidden):
        return False

    return True

def count_nice_strings(strings):
    return sum(1 for s in strings if is_nice(s))


if __name__ == '__main__':
    with open('input/day_05', 'r') as f:
        strings = f.read().strip().splitlines()

    result = count_nice_strings(strings)
    print('Number of nice strings:', result)




def is_nice_2(s: str) -> bool:

    has_pair = False
    for i in range(len(s) - 1):
        pair = s[i:i+2]
        if pair in s[i+2:]:
            has_pair =True
            break
    has_repeat = any(s[i] == s[i+2] for i in range(len(s) - 2))

    return has_pair and has_repeat

def count_nice_strings_part2(strings):
    return sum(1 for s in strings if is_nice_2(s))

if __name__ == '__main__':
    with open('input/day_05', 'r') as f:
        strings = f.read().strip().splitlines()

    result = count_nice_strings_part2(strings)
    print('Number of nice strings under these new rules:', result)
