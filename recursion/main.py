"""Recursion"""


def calculate_muliply(a, b):
    """Calculate the sum of two numbers using recursion"""
    if a == 0:
        return 0

    if a < 0:
        return calculate_muliply(a+1, b) - b
    return calculate_muliply(a-1, b) + b


def sum_of_odds(input_list, i):
    """"Sum of all odds"""
    if i == len(input_list):
        return 0

    is_odd = input_list[i] % 2 != 0

    if is_odd:
        return sum_of_odds(input_list, i+1) + input_list[i]
    return sum_of_odds(input_list, i+1)


def product_of_even_numbers(input_list):
    """Product of even numbers"""
    product = delegate_product_of_even_numbers(input_list, 0)
    if product is None:
        return 0
    return product


def delegate_product_of_even_numbers(input_list, i):
    """Actual recursive function for product of even numbers"""
    if i == len(input_list):
        return None

    product = delegate_product_of_even_numbers(input_list, i+1)

    is_odd = input_list[i] % 2 != 0

    if is_odd:
        return product
    elif product is None:
        return input_list[i]
    else:
        return input_list[i]*product


def reverse_string(input_str):
    """Reverse input string"""
    if len(input_str) <= 1:
        return input_str

    left, right = input_str[0], input_str[-1]
    return right + reverse_string(input_str[1:-1]) + left


def palindrome(input_str):
    """Palindrome logic"""

    if len(input_str) <= 1:
        return True

    if input_str[0] == input_str[-1]:
        return palindrome(input_str[1:-1])
    return False


def find_max_element_index(input_list):
    """Find max element and index"""
    return find_max_element_index_recursive(input_list, 0)


def find_max_element_index_recursive(input_list, index):
    """Recursive function for finding max element and index"""
    if index == len(input_list):
        return [None, None]

    best_match, best_match_index = find_max_element_index_recursive(
        input_list, index+1)

    if best_match is None or input_list[index] > best_match:
        best_match, best_match_index = input_list[index], index

    return best_match, best_match_index


def find_max_elemenet_index_2d(input_list):
    """Find max element and index in 2d list"""
    return find_max_element_index_2d_recursive(input_list, 0, 0)


def find_max_element_index_2d_recursive(input_list, r, c):
    """Recursive function for finding max element and index in 2d list"""
    if r == len(input_list):
        return [None, None]
    if c == len(input_list[r]):
        return find_max_element_index_2d_recursive(input_list, r+1, 0)

    max_row, max_column = find_max_element_index_2d_recursive(
        input_list, r, c+1)

    if max_row is None or max_column is None:
        max_row, max_column = r, c

    if input_list[r][c] > input_list[max_row][max_column]:
        max_row, max_column = r, c

    return [max_row, max_column]


def find_max_divide_conquor(input_list):
    """Find max element and index using divide and conquor"""
    return find_max_divide_conquor_recursive(input_list, 0, len(input_list)-1)


def find_max_divide_conquor_recursive(input_list, i, j):
    """Recursive function for finding max element and index using divide and conquor"""
    if i == j:
        return input_list[i]

    mid = (i+j)//2

    return max(find_max_divide_conquor_recursive(input_list, i, mid), find_max_divide_conquor_recursive(input_list, mid+1, j))


def find_min_divide_conquor(input_list):
    """Find min element and index using divide and conquor"""
    return find_min_divide_conquor_recursive(input_list, 0, len(input_list)-1)


def find_min_divide_conquor_recursive(input_list, i, j):
    """Recursive function for finding min element and index using divide and conquor"""
    if i == j:
        return input_list[i]
    if j-i == 1:
        return min(input_list[i], input_list[j])
    if j-i == 2:
        return min(input_list[i], input_list[i+1], input_list[i+2])

    mid = (j-i)//3
    mid1 = i+mid
    mid2 = i+2*mid

    return min(find_min_divide_conquor_recursive(input_list, i, mid1), find_min_divide_conquor_recursive(input_list, mid1+1, mid2), find_min_divide_conquor_recursive(input_list, mid2+1, j))


def merge_sort(input_list):
    """Merge sort using recursion"""
    if len(input_list) == 0:
        return []

    return merge_sort_recursive(input_list, 0, len(input_list)-1)


def merge_sort_recursive(input_list, i, j):
    """Recursive function for merge sort"""
    if i == j:
        return [input_list[i]]

    mid = (i+j)//2

    return merge(merge_sort_recursive(input_list, i, mid), merge_sort_recursive(input_list, mid+1, j))


def merge(left, right):
    """Merge two sorted lists"""
    result = []
    l, r = 0, 0

    while l < len(left) and r < len(right):
        if left[l] <= right[r]:
            result.append(left[l])
            l += 1
        else:
            result.append(right[r])
            r += 1

    result.extend(left[l:])
    result.extend(right[r:])
    return result


print(merge_sort([3, 1, 2, 0, 5, 7, 9, 2, 4, 6, 8, 0]))
