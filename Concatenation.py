'''
joining or combining 2 or more strings into a single continuous string
->string concatenation is performed using + operator
-> newstring=str1+str2+str3
Note:we can concatenate a string with another string only.

#String Formatting ->it is the process of inserting variable or values into a readymade string template in a clean and readable way without using + operator.
multiple times.
#there are two ways or two types of string formatting
1)f-strings
#syntax:
#variable=f"string with placeholders{variablename"}
->Advantages of f-string
1.It automatically converts the data into string.
2.No use of + operator.
3.It supports or allows expressions inside the placeholder.

2)using format method
#syntax:
newstring="string has empty placeholder{} ".format(variablename)



'''

player="Haaland"
country="Norway"
sport="Football"
age=26
height=6.5
#Holland plays  Football for Norway
s=player+" plays "+sport+" for "+country+" whose age is "+str(age)+" height is "+str(height) 
print(s)

animal="cheetah"
speed="60"
#Cheetah runs at 60 mph
statement=f"{animal} runs at {speed} mph"
print(statement)

statement=f"{player} plays {sport} for {country} whose age is {age+1} and height is {height}"
print(statement)
print("-----------")

s3="{} runs at {} mph".format(animal,speed)
print(s3)

statement="{} plays {} for {} whose age is {} and height is{}".format(player,sport,country,age,height)
print(statement)

d={"name":"yatish","age":45,"salary":54321.5,"ismarried":True}
name=d.get("name")
age=d.get("age")
salary=d.get("salary")
ismarried=d.get("ismarried")
s5=f"{d["name"]} whose age is {d["age"]} gets a salary {d["salary"]} and has a{d["ismarried"]} love"
print(s5)

print("____________")
l=["chandan",56,99999.9,False]

s6=f"{l[0]} whose age is {l[1]} gets a salary {l[2]} and has a {l[3]}love"
print(s6)











