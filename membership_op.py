'''
#Membership operator->It is used to check if an element is present/member of a sequence or collectio
n.
->in,not in
->It results in boolean value
'''

l=[10,20,304,40]
print(30 in l)#False
print(304 in l)#True

l1=(10,20,304,40)
print(304 in l1)

l2={1:10,2:20,3:304,4:40}
print(304 in l2)#False


l2={1:10,2:20,3:304,4:40}
print(40 in l2.values())#True

l2={1:10,2:20,3:304,4:40}
print(34 in l2.values())#False

s="Saksha"
print("ksha" in s)#T




