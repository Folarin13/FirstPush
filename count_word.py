def word_frequency(sentence: str) -> dict[str, int]:
    result = {}
    words = sentence.lower().split()


    for word in words:
        if word in result:
            result[word] += 1
        else:
            result[word] = 1
    return result

print(word_frequency("the quick brown fox jumps over the lazy dog"))    