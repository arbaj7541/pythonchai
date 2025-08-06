#1st
'''class chai:
    def __init__(self, brand,model):
        self.brand = brand
        self.model = model
#2nd Add new functionalty for print full name
    def full_name(self):
        return f"{self.brand, self.model}"

my_chai = chai("lemon", "nimbu")
print(my_chai.brand)
print(my_chai.model)    
print(my_chai.full_name())
  
my_new_chai = chai("mint tea", "adrak")
print(my_new_chai.model)
'''

#3rd question inheritence
'''
class Car:
    def __init__(self, brand,model):
        self.brand = brand
        self.model = model
        
    def full_name(self):
        return f"{self.brand, self.model, self.bettry_size}"
    
class ElectricCar(Car):
   
    def __init__(self, brand,model, bettry_size):
        super().__init__(brand,model)
        self.bettry_size = bettry_size

my_tesla = ElectricCar("tesla", "model s", "86kwh")    
#print(my_tesla.brand)
#print(my_tesla.model)
#print(my_tesla.bettry_size)
print(my_tesla.full_name())    
'''
#4th according to encapsulation

'''class Car:
    def __init__(self, brand,model):
        self.__brand = brand
        self.model = model
    
    def get_brand(self):
        return self.__brand + " !" 
           
    def full_name(self):
        return f"{self.__brand, self.model, self.bettry_size}"
    
    
class ElectricCar(Car):
   
    def __init__(self, __brand,model, bettry_size):
        super().__init__(__brand,model)
        self.bettry_size = bettry_size

my_tesla = ElectricCar("tesla", "model s", "86kwh")    
#print(my_tesla.__brand)
#print(my_tesla.model)
#print(my_tesla.bettry_size)
#print(my_tesla.full_name())  
print(my_tesla.get_brand()) 
'''

#getter and setter method use for checking marks and age

'''class Person:
    def __init__(self, name, age):
        self.__name = name
        self.age = age
    
    def full_name(self):
        return f"{self.__name,self.age}"
    def get_name(self):
        return self.__name
    
    def set_name(self, new_name):
        if new_name != "":
            self.__name = new_name
        else:
            print("Name cannot be empty")
            
p1 = Person("arbaj", 18)

print(p1.full_name())
    
print("name", p1.get_name())

p1.set_name("raja")

print("open set",p1.get_name() )

p1.set_name("")
'''

#5th polymerphishm

'''class Car:
    def __init__(self, brand,model):
        self.__brand = brand
        self.model = model
    
    def get_brand(self):
        return self.__brand + " !" 
           
    def full_name(self):
        return f"{self.__brand, self.model, self.bettry_size}"
    
    def fuel_type(self):
        return("petrol engine")
    
    
class ElectricCar(Car):
   
    def __init__(self, __brand,model, bettry_size):
        super().__init__(__brand,model)
        self.bettry_size = bettry_size
    
    def fuel_type(self):
        return("electic charger")
    

shafari = Car("tata"," supra")
print(shafari.fuel_type())

my_tesla = ElectricCar("tesla", "model s", "86kwh")  
print(my_tesla.fuel_type())  
#print(my_tesla.__brand)
#print(my_tesla.model)
#print(my_tesla.bettry_size)
#print(my_tesla.full_name())  
#print(my_tesla.get_brand()) 
'''

#how to create object method etc
'''class Car:
    total_car = 0
    def __init__(self, brand,model):
        self.__brand = brand
        self.model = model
        Car.total_car += 1
    
    def get_brand(self):
        return self.__brand + " !" 
           
    def full_name(self):
        return f"{self.__brand, self.model, self.bettry_size}"
    
    def fuel_type(self):
        return("petrol engine")
    
    
class ElectricCar(Car):
   
    def __init__(self, __brand,model, bettry_size):
        super().__init__(__brand,model)
        self.bettry_size = bettry_size
    
    def fuel_type(self):
        return("electic charger")
    

shafari = Car("tata"," supra")
print(shafari.fuel_type())
print(Car.total_car)

my_tesla = ElectricCar("tesla", "model s", "86kwh")  
print(my_tesla.fuel_type())  
#print(my_tesla.__brand)
#print(my_tesla.model)
#print(my_tesla.bettry_size)
#print(my_tesla.full_name())  
#print(my_tesla.get_brand()) 
'''
'''num = 10
for i in range(num):
    #print("*")
   # print("*"*num)
   # print("*"*(i+1))
   # print(" "*(num-i-1),*"*")
    #rint(" "*(num-1-i),"*"*i)
    #print(" "*(num-1-i),"*"*(2*i+1))
     print(i*"*",(num-1-i)*"1")'''
 
'''staticMethod'''    
'''class Car:
    total_car = 0
    def __init__(self, brand,model):
        self.__brand = brand
        self.model = model
        Car.total_car += 1
    
    def get_brand(self):
        return self.__brand + " !" 
           
    def full_name(self):
        return f"{self.__brand, self.model, self.bettry_size}"
    
    def fuel_type(self):
        return("petrol engine")
    
    @staticmethod
    def  general_method():
        return "car available"
    
class ElectricCar(Car):
   
    def __init__(self, __brand,model, bettry_size):
        super().__init__(__brand,model)
        self.bettry_size = bettry_size
    
    def fuel_type(self):
        return("electic charger")
    

shafari = Car("tata"," supra")
print(shafari.fuel_type())
print(Car.total_car)
print(shafari.general_method())

my_tesla = ElectricCar("tesla", "model s", "86kwh")  
print(my_tesla.fuel_type())  
#print(my_tesla.__brand)
#print(my_tesla.model)
#print(my_tesla.bettry_size)
#print(my_tesla.full_name())  
#print(my_tesla.get_brand()) 
'''

'''class Car:
    total_car = 0
    def __init__(self, brand,model):
        self.__brand = brand
        self.__model = model
        Car.total_car += 1
    
    def get_brand(self):
        return self.__brand + " !" 
           
    def full_name(self):
        return f"{self.__brand, self.__model, self.bettry_size}"
    
    def fuel_type(self):
        return("petrol engine")
    
    @staticmethod
    def  general_method():
        return "car available"
    
    @property
    def model(self):
        return self.__model
    
    
class ElectricCar(Car):
   
    def __init__(self, __brand,__model, bettry_size):
        super().__init__(__brand,__model)
        self.bettry_size = bettry_size
    
    def fuel_type(self):
        return("electic charger")
    

shafari = Car("tata"," supra")
#shafari.model = "city"
Car("tata", "nexon")
#print(shafari.fuel_type())
#print(Car.total_car)
print(shafari.general_method())
#print(shafari.model)
print(shafari.model)

#my_tesla = ElectricCar("tesla", "model s", "86kwh")  
#print(my_tesla.fuel_type())  
#print(my_tesla.__brand)
#print(my_tesla.model)
#print(my_tesla.bettry_size)
#print(my_tesla.full_name())  
#print(my_tesla.get_brand()) 
'''
'''class Car:
    total_car = 0
    def __init__(self, brand,model):
        self.__brand = brand
        self.__model = model
        Car.total_car += 1
    
    def get_brand(self):
        return self.__brand + " !" 
           
    def full_name(self):
        return f"{self.__brand, self.__model, self.bettry_size}"
    
    def fuel_type(self):
        return("petrol engine")
    
    @staticmethod
    def  general_method():
        return "car available"
    
    @property
    def model(self):
        return self.__model
    
    
class ElectricCar(Car):
   
    def __init__(self, __brand,__model, bettry_size):
        super().__init__(__brand,__model)
        self.bettry_size = bettry_size
    
    def fuel_type(self):
        return("electic charger")
    

shafari = Car("tata"," supra")
#shafari.model = "city"
#Car("tata", "nexon")
#print(shafari.fuel_type())
#print(Car.total_car)
#print(shafari.general_method())
#print(shafari.model)
#print(shafari.model)

my_tesla = ElectricCar("tesla", "model s", "86kwh")
print(isinstance(shafari,Car))
print(isinstance(my_tesla,ElectricCar))
  
#print(my_tesla.fuel_type())  
#print(my_tesla.__brand)
#print(my_tesla.model)
#print(my_tesla.bettry_size)
#print(my_tesla.full_name())  
#print(my_tesla.get_brand()) 
'''



















#for decrator

'''import time
def timer(func):
     def wraper(*args, **kwargs):
         start = time.time()
         result = func(*args, **kwargs)
         end = time.time()
         print(f" {func.__name__} ran in {end-start} time ")
         return result
     return wraper
 
@timer
def example_function(n):
    time.sleep(n)
    
example_function(2)
'''

'''
def tools(func):
    def wrapper(*args, **kwargs):
        arg_value = ", ".join(str(arg) for arg in args)
        kwargs_value = ", ".join(f"{k} = {v}" for k, v in kwargs.items())
        print(f"calling the name of {func.__name__}, with args {arg_value} and kwargs {kwargs_value}")
        return func(*args, **kwargs)
    return wrapper

@tools
def hello():
    print("hello")
@tools
def greetin(name, greeteer = "hello"):
    print(f"{greeteer}, {name}")

hello()
greetin("chai", greeteer="hanji")
'''
#
#import time
#
#def cache(func):
#    cache_value = {}
#    print(cache_value)
#    def wraper(*args):
#        if args in cache_value:
#            return cache_value[args]
#        result = func(*args)
#        cache_value[args]= result
#        return result
#    return wraper
#
#
#@cache
#def add_number(a,b):
#    time.sleep(4)
#    return a+b
#
#print(add_number(3,4))
#print(add_number(2,4))
#print(add_number(4,4))
#


b = "arbaj"
 
for index, char in enumerate(b):
    #print(index, char)
    if char == 'a':
         print(f" 'a' value of  {index}")
    
    
     