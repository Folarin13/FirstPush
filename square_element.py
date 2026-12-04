def square_elements(nums: list[int]) -> list[int]:
    # return list(map(lambda n: n * n,nums))
    return[n * n for n in nums]



print(square_elements([1, 2, 3, 4]))