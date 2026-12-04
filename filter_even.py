def filter_even_numbers(nums: list[int]) -> list[int]:
    return list(filter(lambda x: x % 2 == 0, nums))


print(filter_even_numbers([1, 2, 3, 4, 5, 6]))


