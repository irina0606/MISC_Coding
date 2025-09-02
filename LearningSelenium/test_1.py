import re
import string

"""n = int(input())

numbers = list(range(1, n+1))
print(numbers)


text = "Hello TINA"
match1 = re.search(r"[A-Z]", text)
matches = re.findall(r"[A-Z]", text)
if match1:
    print(match1.group())
if matches:
    print(matches)"""

def print_english_alphabet():
    for code in range(65, 91):  # ASCII codes for A-Z
        print(f"{chr(code)}")

print_english_alphabet()

print(string.ascii_uppercase)
print(string.ascii_lowercase)
print(string.ascii_letters)