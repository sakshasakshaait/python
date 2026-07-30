s1=set()
s1.add(10)
print(s1)
s1.add(20)
print(s1)

s2={11,12,13}
s3={21,22,23}
s2.update(s3)
print(s2)

s2.pop()
rem_ele=s2.pop()
print(rem_ele)
print(s2)

s2={22,23,24,25}
s2.remove(23)
print(s2)


s2={11,12,13}
s2.discard(13)
print(s2)


s2.clear()
print(s2)

s4={10,20,30}
s5={20,30,10,40}
v1=s4.issubset(s5)
print(v1)

v2=s5.issuperset(s4)
print(v2)




s4={10,20,30}
s5={20,30,10,40}
print(s5.isdisjoint(s4))


s6={11,22,33}
s7={33,44,55}
ins=s6.intersection(s7)
print(ins)

ds=s7.difference(s6)
print(ds)





