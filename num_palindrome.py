def palindrome_check(nums):


    original_str = str(nums)
    reversed_str = original_str[::-1]

    if original_str == reversed_str:
        print("Yes. given number is palindrome")
    else:
        print("No. given number is not palindrome")


palindrome_check(121)
palindrome_check(125)



def num_palindrome(nums):

    palin = str(nums)
    return palin == palin[::-1]
print(num_palindrome(121))
print(num_palindrome(125))
