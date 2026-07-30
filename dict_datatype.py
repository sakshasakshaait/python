#It is a predefined class in python
#empty_dict={}#syntax to defin empty dictionary
empty_dict={}
print(type(empty_dict))

d2=dict()#syntax to define empty dictionary using Classname()
print(d2)
print(type(d2))
#Dict is a collection of key-value pairs
#d2={key1:value1,key2:value2,key3:value3,....}

#Features of dictionary
#1.dict is not index based collection,it is based on keys
#2.Dict is an orderedcollection
#3.Key can be homogeneous as well as heterogenous as well values
#4.key does not allow duplicates,value can be duplicated
#5.Dict is a mutable collection.
d2={1:10,2:20,3:30}
# item 1 item2 item3

d3={2:20,2:30,2:40}
print(d3) 

d4={2:20,3:20,4:20}
print(d4)

d2={1:10,2:20,3:30}
#print(d2[0]) k#eyerror

#syntax to access dict value
#ref[key]
#print(d2[2])
d2={1:10,2:20,3:30}
print(d2[2])

print("--------")

#syntax to modify a value
#ref[key]=newvalue
#d2[2]

d3={1:10,2:20,3:30}
print(d3)#ordered collection

print("--------")
d3={1:10,2.2:20,3j:300j}
print(d3)

print("--------")
d5={2:20,2:30,2:40,2:50,3:50}
print(d5)

d4={2:20,3:20,4:20}
print(d4)
#syntax to access a value of dict- ref[key]
#print(d4[0])#keyerror
print(d4[3])
#syntax to modify a value
#ref[key]=newvalue

print("--------")
d4[3]=2000 #modification/updation
print(d4)

d4={2:20,3:20,4:False}
print(d4)
#Note
#only immutable datatypes can be used as key.

d4[30]=2000 
print(d4)
