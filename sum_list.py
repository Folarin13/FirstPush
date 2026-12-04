def sum_list(nums: list[int]) -> int:
    total = 0

    for x in nums:
            total = total + x
    return total


print(sum_list([1, 2, 3, 4, 5]))