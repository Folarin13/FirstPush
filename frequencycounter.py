sentence = "Learning Python is fun!"
vowels = "aeiou"
count = 0

for x in sentence.lower():
    if x in vowels:
        count += 1
print(count)
