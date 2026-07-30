team="Lakshmi Spain Yamal"
#1)ref.title()
#it returns a copy of a string in titlecased(1st letter of each word will be in capital) format.
print(team.title())

#2)ref.capitalize()
#it returns a copy of a string in titlecased(1st letter of 1st word is capitalized.

print(team.capitalize())

#3)ref_upper()
#it returns a new string in uppercase format

print(team.upper())

#4)ref.lower()
#it returns a copy of string in lowercase format.
print(team.lower())
      
#5)ref.isupper()
#it returns true if a string is uppercase.
print(team.isupper())    
s1="SPAIN country"
print(s1.isupper())

#6)ref.islower()
#it returns if a string is lowercase string
print(s1.islower())

#7)ref.swapcase()
#it returns a copy of a string with uppercase and lowercase letters swapped.
print(s1.swapcase())

#8)ref.startswith("substring")
#it returns true if the string is starting with the given substring.
s2="robber is a robber situated in robber colony"
print(s2.startswith("robber is"))

#9)ref.endswith("substring")
#it is going to return true if the string is ending with the given substring.
print(s2.endswith("Society"))

#10)ref.replace("oldsubstring","newsubstring")
#it returns a copy of a string with the replaced substring.
print(s2.replace("robber","police"))

#11)ref.isalpha()
#it returns true if the string is an alphabetic string.
s3="Hahaha"
print(s3.isalpha())

#12)ref.isdigit()
#it returns true is string contains only digits.
s4="12345678a"
print(s4.isdigit())

#13)ref.isalnum()
#it returns true if string contains either alphabets or numbers.
s5="1234sun"
print(s5.isalnum())

s5="1234"
print(s5.isalnum())

s5="1234 sun"
print(s5.isalnum())

#14)ref.count("substring")
#it returns the number of occurrance of the substring.
s6="heheheheheh"
print(s6.count("heh"))

#15)ref.index("substring")
#it returns the first occuring index of the substring.
s7="today is a good day"
print(s7.index(""))

#16)ref.lstrip()
#it returns the copy of string with leading whitespaces removed.
s8="    how are you"
print(s8.lstrip())

#17)ref.rstrip()
#it returns the copy of string with trailing whitespaces removed.
s9="dont speak to me     "
print(s9.rstrip())


#18)ref.strip()
#it removes/returns a copy of string with both trailing and leading spaces removed.
s10=" OMG "
print(s10.strip())

#19)ref.split()
#it returns a list of substrings,split based on the space
s14="Argentina won agaist england by scoring 2-1 in usa"
print(s14.split())

s14="7/16/2026"
print(s14.split("/"))

#20)ref.join(collection of substring)
#it returns a copy of the string wherein it joins the reference after or in between each substring

l=["20","8","1992"]
print("-".join(l))

s15="today is thursday and a hectic day"
print(len(s15.split()))







