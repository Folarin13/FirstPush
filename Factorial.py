factorial = 1
num = 5

for i in range(1, num+2):
        factorial = factorial * i

print(factorial)



def multiplication_sum(num1, num2):

    product = num1 * num2
    if product <= 1000:
        return product
    else:
        return num1 + num2

print(multiplication_sum(200, 30))












factorial = 1
num = 5


for i in range(1, num+1):
        factorial = factorial * i


print(factorial)