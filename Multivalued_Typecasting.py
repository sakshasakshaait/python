l=[10,20,30]
t=(11,22,33)
s={8,7,6}
st="ABC"
d={1:100,2:200,3:300}
b=True

#in multivalued datatypes there is no implicit typecasting.
#list to tuple
print(tuple(l))
#list to set
print(set(l))


#list to dict
#ld=dict(l)
#print(ld)

print(list(t))
print(set(t))

#print(dict(t))
#set
print(list(s))
print(tuple(s))
print(str(s))
#print(dict(s))

print(list(st))
print(tuple(st))
#print(s(st))
#print(d(st))

print(list(d))
print(tuple(d))
print(set(d))
print(str(d))

print(list(d.values()))
print(tuple(d.values()))
print(set(d.values()))
print(str(d.values()))

#we can convert any singlevalued datatype into string
print(str(b))
print(str(s))
print(str(d))

