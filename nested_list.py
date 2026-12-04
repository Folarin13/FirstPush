def sum_nested_list(nested_list: list) -> int:
    total = 0

    for items in nested_list:
        if isinstance(items, list):
            total += sum_nested_list(items) 
        else:
            total += items
    return total

print(sum_nested_list([1, [2, 3], [4, [5]]]))
print(sum_nested_list([[1, 1], 2, [1, 1]]))


# for items in nested_list:
#     if isinstance(items, list):
#         total += sum_nested_list(items)
#     else:
#         total += items 

# return total 
