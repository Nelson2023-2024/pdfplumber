# Python RegEx
A Regular Expression or RegEx is a special sequence of characters that uses a search pattern to find a string or set of strings.

It can detect the presence or absence of a text by matching it with a particular pattern and also can split a pattern into one or more sub-patterns.

## Regex Module in Python
Python has a built-in module named `"re"` that is used for regular expressions in Python. We can import this module by using import statement.

Importing re module in Python using following command:

```
import re
```

### How to Use RegEx in Python?
This Python code uses regular expressions to search for the word `"portal"` in the given string and then prints the start and end indices of the matched word within the string.
```py
import re
s = 'GeeksforGeeks: A computer science portal for geeks'
match = re.search(r'portal',s)
print(match)
print('Start Index:', match.start())
print('End Index:', match.end())

output:
<re.Match object; span=(34, 40), match='portal'>
Start Index: 34
End Index: 40
```

## RegEx Functions
- `re.findall()` - 	finds and returns all matching occurrences in a list
- `re.compile()` - Regular expressions are compiled into pattern objects
- `re.search()` - Searches for first occurrence of character or pattern, or None if no match was found.
- `re.escape()` - Escapes special character
- `re.sub()` - Replaces all occurrences of a character or patter with a replacement string.
- `resubn` - It's similar to re.sub() method but it returns a tuple: (new_string, number_of_substitutions)
- `re.split()` - Split string by the occurrences of a character or a pattern.


### re.findall()
Returns all non-overlapping matches of a pattern in the string as a list. It scans the string from left to right.

**Example**: This code uses regular expression `\d+` to find all sequences of one or more digits in the given string.
```py
import re
string = """Hello my Number is 123456789 and
            my friend's number is 987654321"""
            
regex = '\d+'
match = re.findall(regex, string)
print(match)

output:
['123456789', '987654321']
```

### re.compile()
Compiles a regex into a pattern object, which can be reused for matching or substitutions.

**Example 1:** This pattern [a-e] matches all lowercase letters between **'a'** and **'e'**, in the input string **"Aye, said Mr. Gibenson Stark"**. The output should be **['e', 'a', 'd', 'b', 'e']**, which are matching characters.

```py
import re
p = re.compile('[a-e]')
print(p.findall("Aye, said Mr. Gibenson Stark"))

output:
['e', 'a', 'd', 'b', 'e', 'a']
```
#### Explanation:

- First occurrence is 'e' in "Aye" and not 'A', as it is Case Sensitive.
- Next Occurrence is 'a' in "said", then 'd' in "said", followed by 'b' and 'e' in "Gibenson", the Last 'a' matches with "Stark".
- Metacharacter backslash '\' has a very important role as it signals various sequences. If the backslash is to be used without its special meaning as metacharacter, use'\\'


**Example 2:** The code uses regular expressions to find and list all single digits and sequences of digits in the given input strings. It **finds single digits** with `\d` and **sequences of digits** with `\d+`.

```py
import re
p = re.compile('\d')
print(p.findall("I went to him at 11 A.M. on 4th July 1886"))

p = re.compile('\d+')
print(p.findall("I went to him at 11 A.M. on 4th July 1886"))
output:
['1', '1', '4', '1', '8', '8', '6']
['11', '4', '1886']
```

**Example 3:** Word and non-word characters
- `\w` matches a single word character.
- `\w+` matches a group of word characters.
- `\W` matches non-word characters.

**Example 4:** The regular expression pattern `'ab*'` to **find and list all occurrences of** `'ab'` **followed by zero or more** `'b'` characters. In the input string "ababbaabbb". It returns the following list of matches: ['ab', 'abb', 'abbb'].
```py
import re
p = re.compile('ab*')
print(p.findall("ababbaabbb"))

output:
['ab', 'abb', 'a', 'abbb']
```
#### Explanation:

- Output 'ab', is valid because of single 'a' accompanied by single 'b'.
- Output 'abb', is valid because of single 'a' accompanied by 2 'b'.
- Output 'a', is valid because of single 'a' accompanied by 0 'b'.
- Output 'abbb', is valid because of single 'a' accompanied by 3 'b'.
- NB: Why 'a' alone is valid: The pattern is ab* — the * **means zero or more b's***. Zero is a perfectly valid count. So wherever regex finds an 'a' not followed by a 'b', it still matches — just with zero b's attached.

### re.split()
Splits a string wherever the pattern matches. The remaining characters are returned as list elements.

`re.split()` always returns:
1. Text before the first match
2. Text between matches
3. Text after the last match

Syntax: 
```py
re.split(pattern, string, maxsplit=0, flags=0)
```
- `pattern`: Regular expression to match split points.
- `string`: The input string to split.
- `maxsplit` (optional): Limits the number of splits. Default is 0 (no limit).
- `flags` (optional): Apply regex flags like re.IGNORECASE.

```py
from re import split

print(split('\W+', 'Words, words , Words'))
print(split('\W+', "Word's words Words"))
print(split('\W+', 'On 12th Jan 2016, at 11:02 AM'))
print(split('\d+', 'On 12th Jan 2016, at 11:02 AM'))

output 
['Words', 'words', 'Words']
['Word', 's', 'words', 'Words']
['On', '12th', 'Jan', '2016', 'at', '11', '02', 'AM']
['On ', 'th Jan ', ', at ', ':', ' AM']
```


**Example 2:** Using maxsplit and flags

This example shows how to limit the number of splits using maxsplit, and how flags can control case sensitivity
```py
import re
print(re.split('\d+', 'On 12th Jan 2016, at 11:02 AM', 1))
print(re.split('[a-f]+', 'Aey, Boy oh boy, come here', flags=re.IGNORECASE))
print(re.split('[a-f]+', 'Aey, Boy oh boy, come here'))

output:
['On ', 'th Jan 2016, at 11:02 AM']
['', 'y, ', 'oy oh ', 'oy, ', 'om', ' h', 'r', '']
['A', 'y, Boy oh ', 'oy, ', 'om', ' h', 'r', '']
```
Note: In the second and third cases of the above , [a-f]+ splits the string using any combination of lowercase letters from 'a' to 'f'. The re.IGNORECASE flag includes uppercase letters in the match.

### re.sub()
The re.sub() function replaces all occurrences of a pattern in a string with a replacement string.

syntax:
` re.sub(pattern, repl, string, count=0, flags=0)`

- **pattern**: The regex pattern to search for.
- **repl**: The string to replace matches with.
- **string**: The input string to process.
- **count** (optional): Maximum number of substitutions (default is 0, which means replace all).
- **flags** (optional): Regex flags like re.IGNORECASE.

**Example 1**: The following examples show different ways to replace the pattern 'ub' with '~*', using various flags and count values.

```py
import re

# Case-insensitive replacement of all 'ub'
print(re.sub('ub', '~*', 'Subject has Uber booked already', flags=re.IGNORECASE))

# Case-sensitive replacement of all 'ub'
print(re.sub('ub', '~*', 'Subject has Uber booked already'))

# Replace only the first 'ub', case-insensitive
print(re.sub('ub', '~*', 'Subject has Uber booked already', count=1, flags=re.IGNORECASE))

# Replace "AND" with "&", ignoring case
print(re.sub(r'\sAND\s', ' & ', 'Baked Beans And Spam', flags=re.IGNORECASE))

output:
S~*ject has ~*er booked already
S~*ject has Uber booked already
S~*ject has Uber booked already
Baked Beans & Spam
```

So the full pattern \sAND\s means:

- \s — match one whitespace character (the space before "And")
- AND — match the literal word "And" (case-insensitive due to the flag)
- \s — match one whitespace character (the space after "And")

So it matches " And " — the word AND including both spaces around it.

### re.subn()
re.subn() function works just like re.sub(), but instead of returning only the modified string, it returns a tuple: (new_string, number_of_substitutions)

syntax:
`re.subn(pattern, repl, string, count=0, flags=0)`

Example: Substitution with count

This example shows how re.subn() gives both the replaced string and the number of times replacements were made.
```py 
import re

# Case-sensitive replacement
print(re.subn('ub', '~*', 'Subject has Uber booked already'))

# Case-insensitive replacement
t = re.subn('ub', '~*', 'Subject has Uber booked already', flags=re.IGNORECASE)
print(t)
print(len(t))      # tuple length
print(t[0])        # modified string

output:
('S~*ject has Uber booked already', 1)
('S~*ject has ~*er booked already', 2)
2
S~*ject has ~*er booked already
```

### re.escape()
`re.escape()` function adds a backslash `(\)` before all special characters in a string. This is useful when you want to match a string literally, including any characters that have special meaning in regex (like ., *, [, ], etc.).

Syntax: `re.escape(string)`

Example: Escaping special characters

This example shows how re.escape() treats spaces, brackets, dashes, and tabs as literal characters.
```py
import re
print(re.escape("This is Awesome even 1 AM"))
print(re.escape("I Asked what is this [a-9], he said \t ^WoW"))

output:
This\ is\ Awesome\ even\ 1\ AM
I\ Asked\ what\ is\ this\ \[a\-9\],\ he\ said\ \        \ \^WoW
```

### re.search()
The `re.search()` function searches for the first occurrence of a pattern in a string. It returns a match object if found, otherwise None.

Note: Use it when you want to check if a pattern exists or extract the first match.

Example: Search and extract values

This example searches for a date pattern with a month name (letters) followed by a day (digits) in a sentence.

```py
import re

regex = r"([a-zA-Z]+) (\d+)"
match = re.search(regex, "I was born on June 24")

if match:
    print("Match at index %s, %s" % (match.start(), match.end()))
    print("Full match:", match.group(0))
    print("Month:", match.group(1))
    print("Day:", match.group(2))
else:
    print("The regex pattern does not match.")

output
Match at index 14, 21
Full match: June 24
Month: June
Day: 24
```

## Meta-characters
Metacharacters are special characters in regular expressions used to define search patterns. The re module in Python supports several metacharacters that help you perform powerful pattern matching.

Below is a quick reference table:

- `\` - Used to drop the special meaning of character following it
- `[]` - Represent a character class
- `^` - Matches the beginning
- `$` - Matches the end
- `.` - Matches any character except newline
- `|` - Means OR (Matches with any of the characters separated by it.
- `?` - Matches zero or one occurrence  0 or 1    
- `*` - Any number of occurrences (including 0 occurrences) - or more 0 or more
- `+` - One or more occurences 1 or more
- `{}` - Indicate the number of occurrences of a preceding regex to match.
- `()` - Enclose a group of Regex

###  \ - Backslash
The backslash `(\)` makes sure that the character is not treated in a special way. This can be considered a way of escaping metacharacters.

For example, if you want to search for the dot(.) in the string then you will find that dot(.) will be treated as a special character as is one of the metacharacters (as shown in the above table). So for this case, we will use the backslash(\) just before the dot(.) so that it will lose its specialty. See the below example for a better understanding.

**Example:** The first search `(re.search(r'.', s))` **matches any character, not just the period**, while the second search `(re.search(r'\.', s))` **specifically looks for and matches the period character**.

### [ ] - Square Brackets
Square Brackets `([])` represent a character class consisting of a set of characters that we wish to match. For example, the character class [abc] will match any single a, b, or c. 

We can also specify a range of characters using - inside the square brackets. For example, 

- `[abc]` — pick from a specific list. Match a, b, or c.
- `[a-m]` — pick from a range. The - between two characters means "everything between them in the alphabet."
- `[^a-m]` — the `^` flips it. Match anything that is NOT in the range. This is called an inverted class.
- `[a-zA-Z0-9]` — stack multiple ranges. You can combine as many as you need inside one [ ].
#### NB - The one thing that trips beginners up the most is the `^` symbol — it has two completely different meanings depending on where it appears:
```py
[^a-m]   # INSIDE brackets → means NOT (invert the class)
^hello    # OUTSIDE brackets → means start of string
```

### ^ - Caret
Caret (^) symbol matches the beginning of the string i.e. checks whether the string starts with the given character(s) or not. For example -

- `^g` will check if the string **starts with g** such as geeks, globe, girl, g, etc.
- `^ge` will check if the string **starts with ge** such as geeks, geeksforgeeks, etc.

Example: This code uses regular expressions to check if a list of strings starts with "The". If a string begins with "The," it's marked as "Matched" otherwise, it's labeled as "Not matched".

```py
import re
regex = r'^The'
strings = ['The quick brown fox', 'The lazy dog', 'A quick brown fox']
for string in strings:
    if re.match(regex, string):
        print(f'Matched: {string}')
    else:
        print(f'Not matched: {string}')

output:
Matched: The quick brown fox
Matched: The lazy dog
Not matched: A quick brown fox
```

### $ - Dollar
Dollar($) symbol matches the end of the string i.e checks whether the string ends with the given character(s) or not. For example-

- `s$` will check for the string that ends with a such as geeks, ends, s, etc.
- `ks$` will check for the string that ends with ks such as geeks, geeksforgeeks, ks, etc.

**Example:** This code uses a regular expression to check if the string ends with "World!". If a match is found, it prints "Match found!" otherwise, it prints "Match not found".
```py
import re

string = "Hello World!"
pattern = r"World!$"

match = re.search(pattern, string)
if match:
    print("Match found!")
else:
    print("Match not found.")

output:
Match found!
```

### | - Or
The | operator means either pattern on its left or right can match. a|b will match any string that contains a or b such as acd, bcd, abcd, etc.

### ? - Question Mark
The question mark (?) indicates that the preceding element should be matched **zero or one time**. It allows you to specify that the element is **optional, meaning it may occur once or not at all**.

**For example**, ab?c will be matched for the string ac, acb, dabc but will not be matched for abbc because there are two b. Similarly, it will not be matched for abdc because b is not followed by c.

### * - Star
Star (*) symbol matches zero or more occurrences of the regex preceding the * symbol.

For example, ab*c will be matched for the string ac, abc, abbbc, dabc, etc. but will not be matched for abdc because b is not followed by c.

###  + - Plus
Plus (+) symbol matches one or more occurrences of the regex preceding the + symbol.

For example, ab+c will be matched for the string abc, abbc, dabc, but will not be matched for ac, abdc, because there is no b in ac and b, is not followed by c in abdc.

###  {m, n} - Braces
Braces match any repetitions preceding regex from m to n both inclusive.

For example,  a{2, 4} will be matched for the string aaab, baaaac, gaad, but will not be matched for strings like abc, bc because there is only one a or no a in both the cases

### (<regex>) - Group
Group symbol is used to group sub-patterns.

For example, (a|b)cd will match for strings like acd, abcd, gacd, etc

## Special Sequences
Special sequences do not match for the actual character in the string instead it tells the specific location in the search string where the match must occur. It makes it easier to write commonly used patterns. 

- \A - Matches if the string begins with the given character e.g. \Afor for geeks
- \b - Matches if the word begins or ends with the given character. \b(string) will check for the beginning of the word and (string)\b will check for the ending of the word. e.g. \bge get,geeks 
- \B - It is the opposite of the \b i.e. the string should not start or end with the given regex. e.g. \Bge together
- \d - Matches any decimal digit, this is equivalent to the set class [0-9]
- \D - Matches any non-digit character, this is equivalent to the set class [^0-9] e.g. geeks
- \s - Matches any whitespace character.
- \S - Matches any non-whitespace character
- \w - Matches any alphanumeric character, this is equivalent to the class [a-zA-Z0-9_]. e.g. geeKs4
- \W - Matches any non-alphanumeric character. e.g. >$
- \Z - Matches if the string ends with the given regex e.g. ab\Z abababab


## Match Object
A Match object contains all the information about the search and the result and if there is no match found then None will be returned. Let's see some of the commonly used methods and attributes of the match object.

### Getting the string and the regex