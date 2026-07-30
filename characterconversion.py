'''
Character conversion-> changing a character into its numeric(unicode value) value and viceversa.
->It is a form of explicit typecasting(single valued)
->In python every character is represented by a unicode code point(unique number assigned with that character).

2-> functions that are involved in character conversion
1)ord("character")
#It returns the unicode code(integer) for that given character
#A=65
Z=90
a=97
0=48
9=57
#exactly one character should be given.

2)char(unicode codepoint)
#it returns the corresponding character associated with that unicode code point.



'''
print(ord("A"))
print(ord("Z"))
print(ord("a"))
print(ord("z"))
print(ord(" "))
print(ord("0"))
print(ord("9"))

print("____________")
print(chr(65))
print(chr(90))





