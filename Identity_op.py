'''
#Identity Operator->Is used to compare the memory location of two values or variables.
->is,is not
->It results in a boolean value
'''
a=100
b=a
print(a is b)#True
print(a is not b)#False

l1=[10,20,30]
l2=l1
print(l1 is l2)#True

l3=[11,22,33]
l4=[11,22,33]
print(l3 is l4)#False(memory comparison)
print(l3==l4)


