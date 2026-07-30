empty_tuple=()
print(empty_tuple)
print(type(empty_tuple))

obj_ref=tuple()
print(obj_ref)
print(type(obj_ref))
print(len(obj_ref))

print("----")
filled_tuple=(1,2,3,4,5)
print(filled_tuple)

print("____")
t=(11,12,-3,49)
print(t)

print("________")
v=(123,)#to have one element in tuple
print(type(v))

t=(10,20,30,40,50,40)
print(t)
#t[0]=2

t=(10,20,30,40,50,40)
print(t)
#t[0]=2
print(t[0])

t=(10,20,10,20,30,10,40)
print(t.index(20,2,5))
print(t.count(20))




