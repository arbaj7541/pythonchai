#1st
'''
def even_funtion(limit):
    for i in range(1, limit + 1):
        if i % 2 == 0:
            print(i)
        
even_funtion(10)
'''
#2nd
'''
def calculater_function(a):
    return  a**2
result = calculater_function(4)
print(result)
'''

#3rd
'''
def sum_of_two_number(a,b):
    return a+b
total = sum_of_two_number(41,45)
print(total)
'''
#4rth
'''
def multiply(a1,a2):
    return a1 * a2
print(multiply(5,5))
print(multiply('a',5))
print(multiply(5,'a'))


def multiply(a1,a2):
    return a1 + a2
print(multiply(5,5))
print(multiply('b','a'))
'''

#5th
'''
import math
def area_circum(radius):
    area = float(math.pi * radius **2)
    circumference = float(2 * math.pi *radius)
    return area, circumference

a,b =area_circum(5)
print(a,b)
'''
 #6th
'''
def gret(name = "user"):
    return "hi " + name + "!"
print(gret("arbaj"))
'''   
# 7th create a program for cube using by lembda
'''
cube = lambda x: x**3
print(cube(3))
'''
# 8th print sum all variable and multiplication
'''
def sum_all(*args):
    print(args)
    for i in args:
        print( i * 2)
    return sum(args)
print(sum_all(1,2,3,4))
'''

#9th
'''
def print_kwargs(name, power):
    print("Name", name, "Power", power)
    
print_kwargs(name="saktiman", power="lazer")
'''
'''
def print_kwargs(**kwarsg):
    for key, value in kwarsg.items():
         print(f"{key}: {value}")
   
    
print_kwargs(name="saktiman", power="lazer")
print_kwargs(name="saktiman")
print_kwargs(name="saktiman", power="lazer", animy ="Dr.archita")
'''

#10
# write a generator function that yields even number up to special limit
'''
def genarator_even(limit):
    for i in range(2, limit+1, 2):
        yield i

for num in genarator_even(10):
    print(num)
'''
#11 recursion function for fectorial
def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n-1)