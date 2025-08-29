#Variables
x = 5
y = "Hello, World!"
print(x)
print(y)    

#casting
x = str(3)    # x will be '3'
y = int(3)    # y will be 3
z = float(3)  # z will be 3.0
print(x)
print(y)
print(z)

#Get the type
x = 5
y = "Hello, World!" 
print(type(x))
print(type(y))

#Single or Double Quotes
x = "John"
y = 'John'
print(x)
print(y)

#Case-Sensitive
a = 4
A = "Sally"
print(a)
print(A)

#variable names
car = "mine"
_car = "yours"
car2 = "his"
CAR = "hers"
print(car)
print(_car)
print(car2)
print(CAR)

#Multiple Values to Multiple Variables
#many values to many variables
x, y, z = "Orange", "Banana", "Cherry"
print(x)
print(y)
print(z)

#one value to multiple variables
x = y = z = "Orange"
print(x)
print(y)    
print(z)

#output Variables
x = "Python is "
y = "awesome"
z = x + y
print(z)

#for numbers
x = 5
y = 10
print(x + y)

#Global Variables
x = "awesome"
def myfunc():
    print("python is " + x)
myfunc()

#local variables
x = "awesome"
def myfunc():
    x = "fantastic"
    print("python is " + x)
myfunc()
print("python is " + x)

#global keyword allows you turn the local variable into a global variable to be used outside of the function
def myfunc():
    global x
    x = "fantastic"
myfunc()
print("puthon is " + x)

x = "awesome"
def myfunc():
    global x
    x = "fantastic"
myfunc()
print("python is " + x)

#python identity operators
x = ["apple","banana"]
y = ["apple","banana"]
z = x
print(x is z) #true because z is the same object as x
print(x is y) #false because x is not the same object as y, even if they have the same content
print(x == y)   #true because x is equal to y