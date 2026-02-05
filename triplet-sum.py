"""Triplet sum"""
# Input: nums = [0, -1, 2, -3, 1]
# Output: [[-3, 1, 2], [-1, 0, 1]]


from typing import List


def triplet_sum_brute_force(nums: List[int]) -> List[List[int]]:
    """Triplet brute force"""

    triplets = set()
    n = len(nums)

    for i in range(n):
        for j in range(i+1, n):
            for k in range(j+1, n):
                if nums[i] + nums[j] + nums[k] == 0:
                    triplets.add(tuple(sorted([nums[i], nums[j], nums[k]])))

    return [list(triplet) for triplet in triplets]


def two_pair_sum(nums: List[int], start, target: int) -> List[List[int]]:
    """Two pair sum"""
    pairs = []
    left, right = start, len(nums)-1
    while left < right:
        current_sum = nums[left] + nums[right]

        if current_sum == target:
            pairs.append([nums[left], nums[right]])
            left += 1
            while left < right and nums[left] == nums[left-1]:
                left += 1
        elif current_sum < target:
            left += 1
        else:
            right -= 1
    return pairs


def triplet_sum_two_pointer(nums: List[int]) -> List[List[int]]:
    """Triplet two pointer"""
    nums.sort()
    triplets = []
    n = len(nums)
    for i in range(n):
        if nums[i] > 0:
            break
        if i > 0 and nums[i] == nums[i-1]:
            continue
        pairs = two_pair_sum(nums, i+1, -nums[i])
        for pair in pairs:
            triplets.append([nums[i]] + pair)
    return triplets


if __name__ == "__main__":
    # print('triplet sum brute force')
    # print(triplet_sum_brute_force([0, -1, 2, -3, 1]))
    # print('triplet sum two pointer')
    print(triplet_sum_two_pointer([0, -1, 2, -3, 1]))
