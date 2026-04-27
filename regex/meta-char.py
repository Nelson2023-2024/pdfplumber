import re

s = 'geeks.forgeeks'

# without using \
match = re.search(r'.', s)
print(match)

# using \
match = re.search(r'\.', s)
print(match)

print()

string = "The quick brown fox jumps over the lazy dog"

result = re.findall(r'[a-m]', string)

print(result)

print()

strings = ['The quick brown fox', 'The lazy dog', 'A quick brown fox']

for string in strings:
    if re.match(r'^The', string):
        print(f'Matched: {string}')
    else:
        print(f'Not matched: {string}')

print()

string = "Hello World!"
pattern = r"World!$"

match = re.search(pattern, string, flags=re.IGNORECASE)
if match:
    print("Match found!")
else:
    print("Match not found.")