"""Lexicographical Sequence"""
# Input: s = 'abcd'
# Output: 'abdc'

# Input: s = 'dcba'
# Output: 'abcd'


def lexicographical_sequence(s: str) -> str:

    letters = list(s)
    n = len(s)

    pivot = n-2

    while pivot >= 0 and letters[pivot] >= letters[pivot+1]:
        pivot -= 1

    if pivot == -1:
        return "".join(reversed(letters))

    rightmost_successor = n-1

    while rightmost_successor >= 0 and letters[rightmost_successor] <= letters[pivot]:
        rightmost_successor -= 1

    letters[pivot], letters[rightmost_successor] = letters[rightmost_successor], letters[pivot]

    letters[pivot+1:] = reversed(letters[pivot+1:])

    return "".join(letters)


if __name__ == "__main__":
    print(lexicographical_sequence("abcd"))
    print(lexicographical_sequence("abdc"))
