data = [1, 2, 2, 3, 4, 4, 4, 5]

new_lists = []

for x in data:
    if x not in new_lists:
        new_lists.append(x)

print(new_lists)


# print(list(set(data))) Shortest method
