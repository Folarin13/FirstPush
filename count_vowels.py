def count_vowels(s: str) -> int:
    count = 0
    vowels = "aeiou"


    for alpha in s.lower():
         if alpha in vowels:
          count += 1

    return count
print(count_vowels( "Hello World"))
    
    