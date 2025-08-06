# count positive number 
'''
numbers = [1,2,3,-4,-5,-6,-7,8,-9,10]
positive_numver_count = 0
for num in numbers:
    if num > 0:
        positive_numver_count += 1
print("final count of positive number is : ", positive_numver_count)
'''  
 
# summ of even number in given a n number   
'''
n = 10
sum_even = 0

for i in range(1, n+1):
    if i % 2 == 0:
        sum_even += 1 
print("sum of even number is :", sum_even)
'''

# summ of odd number given value 
'''
n = 15
sum_odd = 0
for i in range(1, n+1):
    if i % 2 != 0:
        sum_odd += 1
print("total number of odd value in given value of n ", sum_odd)
'''

# print the table and skip the value of 5
'''
number = 3
for i in range(1, 11)
    if i == 5:
        continue
    print(number, 'X', i, '=', number*i)

number = int(input("Enter the number:"))
for i in range(1,11):
    print(number, 'X', i, '=', number*i)
'''

#reverse string
'''
input_str = input("enter the value")
reversed_str = " "

for char in input_str:
    reversed_str = char + reversed_str
print(reversed_str)
'''

# first non repeated char in string
'''
input_str = input("enter the value: " )

for char in input_str:
    print(char)
    if input_str.count(char) == 1:
        print("result : ", char)
'''

#factorial
'''
number = int(input("Enter the number :"))
factorial = 1

for i in range(1, number+1):
    factorial *= i
print("number of factorial := ", factorial )
'''
'''
number = int(input("Enter the number :"))
factorial = 1
while number >= 1:
    factorial = factorial * number
    number = number - 1
print("number of factorial := ", factorial )
'''
# input the value 1 and 10 check the input value are exist in 1 and 10 or not
'''
while True:
    number = int(input("enter value between 1 and 10: "))
    if 1<= number <= 10:
        print("thanks")
        break
    else:
        print("invalid input try again")
'''
#prime number or not-prime number
'''
number = int(input("enter the number: " ))
is_prime = True
if number > 1:
    for i in range(2, number):
        if (number % i) == 0:
            is_prime = False
            break
print(is_prime)
'''

#check if all element in a list are unique. if a duplicate is found, exit the loop and print the duplicate
'''
items = ["apple", "mango", "banana", "apple", "orange", "banana"]
unique_item = set()
for item in items:
    if item in unique_item:
        print("duplicate_item :" , item)
    unique_item.add(item)
'''


# implement an exponential backoff stratgy  that doubles the wait time between retries, starting from 1 second, but stops after 5 retries

'''
import time
wait_time = 1
max_retries = 5
attempts = 0

while attempts < max_retries:
    print("Attemp", attempts+1, "- wait_time", wait_time,)
    time.sleep(wait_time)
    wait_time *= 2
    attempts += 1
'''