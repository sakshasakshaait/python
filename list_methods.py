#ref_var.reverse()
l=[1,4,3j,7.5]
l.reverse()
print(l)

#ref_var.sort()
#It sorts the list in ascending order by default
l10=[1,3,2,4]
l10.sort()
print(l10)

l2=[11,13,15,12,8,9]
l2.sort()
print(l2)

#l2=[11.5,13j,15,12,8,9] #TypeError: '<' not supported between instances of 'complex' and 'float'
l2.sort()
print(l2)

l10=[1,3,2,4]
l10.sort()
print(l10)

l2=[11,13,15,12,8,9]
l2.sort()
print(l2)
print("----")
print(l2[5])
print(l2[-1])
print(l2[0]+l2[5])#sum

l2.sort( reverse=True)
print(l2)




