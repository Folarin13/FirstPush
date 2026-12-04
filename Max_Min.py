def find_min_max(nums: list[int]) -> tuple[int, int]:
    max_val = nums[0]
    min_val = nums[0]

    for x in nums:
        if x > max_val:
            max_val = x
        if x < min_val:
            min_val = x

    return (min_val, max_val)


print(find_min_max([3, 1, 9, 4, 2, 7]))


nums = [3, 1, 9, 4, 2, 7]

maximum = max(nums)
minimum = min(nums)

print(maximum, minimum)