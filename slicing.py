'''Slicing->It is a process of extracting a part of a sequence type in python.
      ->works only on index based order collection(sequence).
      ->uses special slice operator :,inside the brackets.

syntax

sequence[startindex:stopindex:step]

#startindex->indexfrom which u begin to slice
       ->it is inclusive(taken into consideration)
       ->default value 0
       
#stopindex->index upto which u want to slice
       ->it is exclusive( not taken into consideration)
       ->default value len(sequence)

#step->it tells by how much to move after each element
      ->decides the direction of slicing if (+ve ->left to right,-ve ->right to left)
      ->default of step is 1.
'''

l=[10,20,30,40,50,60,70,80]
print(l[-2:-6:-3])
print(l[0:len(l):1])

print(l[-1:-len(l)-1:-1])

l="PYTHON"
print(l[::-1])

cid="1DT22EC137"
print(cid[5:7:1])

cid.replace("EC","ME")
print(cid)


      



      
      

      
      
       
