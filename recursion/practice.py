"""practice"""


def merge_sort(input_list):

    return delegate_merge_sort(input_list, 0, len(input_list)-1)


def delegate_merge_sort(input_list, i, j):
    if i >= j:
        return [input_list[i]]

    mid = (i+j)//2

    return merge(delegate_merge_sort(input_list, i, mid), delegate_merge_sort(input_list, mid+1, j))


def merge(list_1, list_2):
    result = []
    l, r = 0, 0
    while l < len(list_1) and r < len(list_2):
        if list_1[l] < list_2[r]:
            result.append(list_1[l])
            l += 1
        else:
            result.append(list_2[r])
            r += 1

    result.extend(list_1[l:])
    result.extend(list_2[r:])
    return result


print(merge_sort([1, 2, 3, 4, 5, 6, 7, 8, 9, 0]))
