def reverse_string(s: str) -> str:
    result = ""

    for x in s:
        result = x + result
    return result 

print(reverse_string("python"))