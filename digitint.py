number = 7536

result = int(str(number)[::-1])

print(result)

number = 7536

while number > 0:

    digit = number % 10

    number = number // 10

    print(digit, end=" ")