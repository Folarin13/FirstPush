def longest_word(words):
    #  return max(words, key=len)

    longest = words[0]
    for word in words:
     if len(word) > len(longest):
          longest = word
    return longest

print(longest_word( ["cat", "elephant", "dog", "hippopotamus"]))
print(longest_word(["apple", "pear", "peach"]))