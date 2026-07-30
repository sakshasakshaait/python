s1=set()

#1)ref.add(object)
#It adds the object randomly into set

s1.add(10)
print(s1)
s1.add(20)
print(s1)

#2)ref.update(collection)
#It copies and add the element of collection into set
s2={11,12,13}
s3={21,22,23}
s2.update(s3)
print(s2)

#3)ref.pop()
#It removes random element from a set
s2.pop()
rem_ele=s2.pop()
print(rem_ele)
print(s2)

#4)ref.remove(object)
#it removes the specified object from set
s2.remove(11)
print(s2)#keyerror

#5)ref.discard(object)
#it removes the specified object from the set
#if object is not present,it does not raise any error
s2.discard(13)
print(s2)

#6)ref.clear()
#it clears all the set elements at once
s2.clear()
print(s2)
#8 ref.issuperset(set)

print("-------")
#9)ref.isdisjoint(set)
#it returns false if there is any common element between the set
s4={10,20,30}
s5={20,30,10,40}

print(s4.isdisjoint(s5))
print(s5.isdisjoint(s4))

#10)set1.union(set2)
#it returns a new set which contains the unique elements of both sets
print("-----------")
s6={11,22,33}
s7={33,44,55}
us=s6.union(s7)
print(us)

#11)set1.intersection(set2)
#it will return a new set which having only the common elements of both sets
ins=s6.intersection(s7)
print(ins)

#12)set1.difference(set2)
#it returns a new set that contains elements present in the first set,but not present in the second set
ds=s6.difference(s7)
print(ds)

ds=s7.difference(s6)
print(ds)

#13)set1.symmetric_difference(set2)
#it returns a new set that contains uncommon elements of both sets
uns=s6.symmetric_difference(s7)
print(uns)



