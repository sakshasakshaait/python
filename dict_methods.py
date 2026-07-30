d1={1:10,2:20,3:30}
#methods of dictionary

#1)ref.get(key)
#it returns the value if key is present,else it returns none.

print(d1.get(2))
print(d1.get(211))

#2)ref.setdefault(key,value)
#if the key is not present it adds the key with the given value.
print("___________")
d1.setdefault(4,400)
print(d1)

v=d1.setdefault(2)
print(v)#if key is not presen,it returns the corresponding value.



#3)ref.update(dict)
#it copies and adds the items of one dictionary into another dict.

d2={7:70,8:80,9:90}
d1.update(d2)
print(d1)

#4)ref.pop(key)#it returns the value and removes that specific item

red_val=d1.pop(1)
print(red_val)
print(d1)

#5)ref.popitem()
#it removes and returns the last item from the dictionary.
item=d1.popitem()
print(item)
print(d1)

#6)ref.clear() 
d1.clear()
print(d1)

#7)ref.keys()#it displays/returns all the keys of te dictionary.

d2.keys()
print(d2.keys())

#8)ref.values()#it displays/returns all the values of te dictionary.
print(d2.values())

#9)ref.items()#it displays/returns all the items in tuple form.
print(d2.items())

#10)ref.fromkeys(collection,optionalvalue)
#it creates a dictionary with each key having that optional value.
d3={}
nd=d3.fromkeys( [1,2,3],100)
print(nd)

d3={}
nd=d3.fromkeys( [11,22,33],0)
print(nd)

d3={}
nd=d3.fromkeys([11,22,33])
print(nd)

