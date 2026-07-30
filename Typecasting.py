#Parsing->converting string into its corresponding single valued datatype.

s="10"
i=int(s)
print(i)
print(type(i))

s2="2.5"
f=float(s2)
print(f)

s3="3j"
c=complex(s3)
print(s3)
print(type(c))

print(bool({0.1}))
print(bool("0.0"))

print(bool("False")) #True
print(bool("True"))#True



