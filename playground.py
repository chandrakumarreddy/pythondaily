"""Playground"""


def rotate_array_in_place_left(arr, s):
    """Inplace array rotation"""

    if not arr:
        return arr

    n = len(arr)
    # s %= n

    def rotate(start, end):
        while start < end:
            arr[start], arr[end] = arr[end], arr[start]
            start += 1
            end -= 1

    if s > 0:
        s %= n
        rotate(0, n-1)
        rotate(0, s-1)
        rotate(s, n-1)

    elif s < 0:
        s = abs(s) % n
        rotate(0, s-1)
        rotate(s, n-1)
        rotate(0, n-1)
    else:
        return arr


input_arr = [1, 2, 3, 4, 5]
rotate_array_in_place_left(input_arr, -2)
print(input_arr)
