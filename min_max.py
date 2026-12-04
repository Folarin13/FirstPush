nums = [45, 2, 89, 12, 7]


largest = max(nums)
Smallest = min(nums)

print(largest, Smallest)

def min_max(nums):

    max_val = nums[0]
    min_val = nums[0]

    for num in nums:
     if num > max_val:
        max_val = num
     if num < min_val:
        min_val = num

    return (max_val, min_val)
print(min_max([45, 2, 89, 12, 7]))

