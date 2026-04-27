import re
pattern = re.compile('[a-e]')
print(pattern.findall("Aye, said Mr. Gibenson Stark"))


p = re.compile('\d')
print(p.findall("I went to him at 11 A.M. on 4th July 1886"))

p = re.compile('\d+')
print(p.findall("I went to him at 11 A.M. on 4th July 1886"))

print("--------------------------------w------------------")
p = re.compile('\w')
print(p.findall("He said * in some_lang."))

p = re.compile('\w+')
print(p.findall("I went to him at 11 A.M., he \
said *** in some_language."))

p = re.compile('\W')
print(p.findall("he said *** in some_language."))



p = re.compile('ab*')
print(p.findall("ababbaabbb"))