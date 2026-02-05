"""Trapping rain water"""
# Input: heights = [2, 7, 8, 3, 7, 6]
# Output: 24


from typing import List


def trapping_rain_water_brute_force(nums: List[int]) -> int:
    """Trapping rain water brute force"""
    n = len(nums)
    max_water = 0

    for i in range(n):
        for j in range(i+1, n):
            water = min(nums[j], nums[i]) * (j-i)
            max_water = max(max_water, water)
    return max_water


def trapping_rain_water_two_pointer(nums: List[int]) -> int:
    """Trapping rain water two pointer"""
    max_water = 0
    left, right = 0, len(nums)-1
    while left < right:
        water = min(nums[left], nums[right]) * (right-left)
        max_water = max(max_water, water)
        if nums[left] < nums[right]:
            left += 1
        elif nums[left] > nums[right]:
            right -= 1
        else:
            left += 1
            right -= 1
    return max_water


if __name__ == "__main__":
    print(
        f'using brute force {trapping_rain_water_brute_force([2, 7, 8, 3, 7, 6])}')
    print(
        f'using two pointer {trapping_rain_water_two_pointer([2, 7, 8, 3, 7, 6])}')
