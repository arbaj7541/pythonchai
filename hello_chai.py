print("hello i am arbaj ali ")

'''

def chai(n):
    print(n)

chai("lemon tea")
chai_one = "lemon tea"
chai_two = "masala tea"
chai_three = "ginger tea"


squerd_number = [x**2 for x in range(10)]
print(squerd_number)


#dictionary nested dictionary

tea_shope = {
    "chai":{"mashala":"test", "lemon":"mild"}, "test":{"black":"kadwa", "ginger":"fresh"} 
}
print(tea_shope)
print(tea_shope["chai"])
print(tea_shope["chai"]["mashala"])

'''
'''
squared_num = {x:x**2 for x in range(10)}
print(squared_num)

    

squared_num = {x:x**3 for x in range(100)}
#print(squared_num)

for squared in squared_num:
    print(squared, squared_num[squared])
#squared_num = {x*x**2 for x in range(10)}
#print(squared_num)

'''

'''
keys = ["lemon", "mint", "ginger"]
print(keys)
defult_value = "hard"

tea_dict = dict.fromkeys(keys, defult_value)
print(tea_dict)
'''


# age catogrision 1

'''
age = int(input("provide me an age: "))
if age < 13:
    print("child")
elif age < 20:
    print("fresher")
elif age < 35:
    print("adult")
else:
    print("old")

'''

# problem 2  MOvie tickets are priced based on age: $12 for adults (18 and over), $8 for children, everyone gets discount $2 on wednesday
'''
age = int(input("enter your age: "))
day = input("enter day today: ")

price = 22 if age >= 18 else 8

if day == "wednesday":
    price = price-2
print(price)

'''
 
# problem 3  Assign a letter grade based on a student'Score: A(90-100), B(80-90), C(70-79), D(60-69), F(bellow 60)
'''
marks = int(input("enter student marks: "))
Grade = ["A", "B", "C", "D", "Fail"]

if marks >= 101:
    print("please verify your marks: ")
    exit()
if marks >= 90:
    print(Grade[0])
elif marks >= 80:
    print(Grade[1])
elif marks >= 70:
    print(Grade[2])
elif marks >= 60:
    print(Grade[3])
else:
    print(Grade[4])
'''
# problem 4 : Determine if a fruit is ripe , unrripe and overripe on its color(e.g , Banana:Green-Unripe, yellow-Ripe, Brown-overripe)
'''
fruits = "Banana"
rape = ["ripe", "unripe", "overripe"]
color = input("enter the color: ")

if fruits == "Banana":
    if color == "green":
        print("Ripe")
    elif color == "yellow":
        print("unripe")
    elif color == "brown":
        print("overRipe")
'''

# problem 5 : Suggest an activity based on the weather (e.g: Sunny- goto walk, rainy-read a book, Snowy- Build a Snowman)
'''
weather = "snowy"
if weather ==  "sunny":
    activity = "Go for a Walk"
elif weather == "Rainy":
    activity = "Read a Book"
elif weather == "snowy":
    activity = "Build a snowman"
print(activity)
'''

#problem 6: Choose a made of transportation based on the distance(e.g, <3 km: walk, 3-15km: Bike, >15km: car)

'''
killometer = int(input("enter the km: "))
activity = ["Walk", "Bike", "Car"]
if killometer < 3:
    print(activity[0])
elif killometer <=15:
    print(activity[1])
elif killometer > 15:
    print(activity[2])
print("AI recomend you the tyransport )
'''

#problem 7: Customized a coffe order: "small", "medium", "large" with an option for "Extra shot" of espresso
'''
order_size = "medium"
extra_short = True
if extra_short:
    coffee = order_size  + " coffee with an extra shot"
else:
    coffee = order_size +"coffee"
print("order: ", coffee)
'''

#problem 8: password cheker
'''
password = input("Enter the password: ")
password_length = len(password)
if password_length <=6:
    strength = "small"
elif password_length <=10:
    strength = "medium"
else:
    strength = "large"
print("Password strength is: ", strength)
'''

# find the leap year or not leap year

'''
year = int(input("enter the year: "))
if(year % 4 == 0) and (year % 100 != 0 or year % 400 == 0):
    print(f"{year} is a leap year")
else:
    print(f"{year} is NOT a leap year")
'''