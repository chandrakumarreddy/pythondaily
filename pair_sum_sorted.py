# Input: nums = [-5, -2, 3, 4, 6], target = 7
# Output: [2, 3]

from typing import List


def pair_sum_sorted(nums: List[int], target: int) -> List[int]:
    """Pair sum in sorted array"""
    n = len(nums)
    for i in range(n):
        for j in range(i+1, n):
            if nums[i] + nums[j] == target:
                return [i, j]
    return []


def pair_sum_sorted_two_pointer(nums: List[int], target: int) -> List[int]:
    """two sum using two pointer"""
    left, right = 0, len(nums) - 1
    while left < right:
        current_sum = nums[left] + nums[right]
        if current_sum < target:
            left += 1
        elif current_sum > target:
            right -= 1
        else:
            return [left, right]
    return []


if __name__ == "__main__":
    # pair sum in sorted array
    print("Pair sum in sorted array")
    print(pair_sum_sorted([-5, -2, 3, 4, 6], 7))
    print(pair_sum_sorted([1, 1, 1], 2))
    # pair sum using two pointer
    print("Pair sum using two pointer")
    print(pair_sum_sorted_two_pointer([-5, -2, 3, 4, 6], 7))
    print(pair_sum_sorted_two_pointer([1, 1, 1], 2))
