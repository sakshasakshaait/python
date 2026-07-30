'''
#input is a predefined function in python which is used to take input from user(via keyboard).
->Anything entered by the user is always accepted/received in the form of string.
#syntax
->input("message or prompt which should be displayed to the user")
->Note-> input function returns a string accept it in the form of variable.
->input function is used to make the program more interactive and helps accept menu choices or values.
'''
name=input("Enter your name")
print(name)
print(type(name))

age=int(input("Enter your age"))
print(age+5)

height=float(input("enter your height"))
print(height+2)

i=bool(input("Are you an Indian Citizen"))
print(i)
print(type(i))

#eval->It is a predefined function in python that evaluates a string as a python expression and returns the result.

#->expression->It is a combination of operators,values,variables, functions that gives a single output when evaluated/calculated.
'''
#syntax to call eval function
variable=eval("string with expression")
#Note: eval can also Autodecide the type and perform typecasting automatically.
'''
a=20
b=5
l=[10,20,30]
result=eval("a+b-len(l)")
print(result)
print(type(result))

print
result=eval("a+b-len(l)")
print(result)
print(type(result))

result=eval(input("Are u an indian citizen"))
print(result)
print(type(result))
#eval should be used to accept boolean value and expression.






