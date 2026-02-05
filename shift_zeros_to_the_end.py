"""Shift zeroes to the end"""

# Input: nums = [0, 1, 0, 3, 2]
# Output: [1, 3, 2, 0, 0]

from typing import List


def shift_zeros_to_end_brute_force(input_nums: List[int]):
    """Brute Force"""
    n = len(input_nums)
    temp = [0]*n
    i = 0

    for num in input_nums:
        if num != 0:
            temp[i] = num
            i += 1

    for j in range(n):
        input_nums[j] = temp[j]


def shift_zeros_to_end_optimised(input_nums: List[int]):
    """Optimised"""
    n = len(input_nums)
    left = 0
    for right in range(1, n):
        if input_nums[right] != 0 and left != right:
            input_nums[left], input_nums[right] = input_nums[right], input_nums[left]
            left += 1


if __name__ == "__main__":
    nums1 = [0, 1, 0, 3, 2]
    shift_zeros_to_end_brute_force(nums1)
    print(f"Brute force {nums1}")

    nums2 = [0, 1, 0, 3, 2]
    shift_zeros_to_end_optimised(nums2)
    print(f"Optimised {nums2}")
