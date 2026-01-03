
def print_occurance(func):
    def wrapper(text):
        result = func(text)
        for word, count in result:
            print(f"{word} occured {count} times")
        return result
    return wrapper




@print_occurance
def counter_letter(sample_text):
    occurance= {}
    for word in sample_text.lower().strip().replace(" ", ""):
        occurance[word] = occurance.get(word, 0) + 1
    return sorted(occurance.items())

print(counter_letter("I am Javed Hassan and I am a better programmer than yesterday!"))