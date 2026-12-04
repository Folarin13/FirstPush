def list_comparison(nums):

    first_num = nums[0]
    last_num = nums[-1]

    if first_num == last_num:
        return True
    
    return False

print(list_comparison([10, 20, 30, 40, 10]))
print(list_comparison([75, 65, 35, 75, 30]))