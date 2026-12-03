#Problem 1: Dictionary word counter
def word_count(text):
    count_of_words = {}
    for word in text.lower().split():
        count_of_words[word] = count_of_words.get(word, 0) + 1
    
    return count_of_words

print(word_count("The cat and the hat and THE bat"))
# {"the": 3, "cat": 1, "and": 2, "hat": 1, "bat": 1}
print(word_count(""))


# Problem 2 — Sets: Playlist Comparison 
a = ["Yesterday", "Imagine", "Hello", "Imagine"]
b = ["Hello", "Respect", "Yesterday", "Jolene"]

def compare_playlists(a, b):
    a_set = set(a)
    b_set = set(b)
    result = {
        "both": sorted(a_set & b_set),
        "only_a": sorted(a_set - b_set),
        "only_b": sorted(b_set - a_set)
    }
    return result

print(compare_playlists(a, b))

# {
#"both": ["Hello", "Yesterday"],
#"only_a": ["Imagine"],
#"only_b": ["Jolene", "Respect"],
#}

#problem 3 
import re

def find_phone_numbers(text):
    return re.findall(r"\d{3}-\d{3}-\d{4}", text)




texts = """
Call 303-555-1234 or 720-555-9876 after 5pm.
Office ext. 4521, old fax 303-555-12.
"""
print(find_phone_numbers(texts))

# ["303-555-1234", "720-555-9876"]
print(find_phone_numbers("no numbers here"))
# []



#Problem 5
def sum_digits(n):
    if n < 10: #this be the base case
        return n
    return n % 10 + sum_digits(n // 10)



print(sum_digits(1234)) # 10 (1 + 2 + 3 + 4)
print(sum_digits(9045)) # 18
print(sum_digits(7)) # 7
print(sum_digits(0))