
#
from colorama import Fore, Style
#
#print(Fore.RED + "This is red text")
#print(Fore.GREEN + "This is green text")
#print(Style.RESET_ALL + "Back to normal")
#


#fruits = ['helo','raja','google','map']
#    
#def application():
#    for i in range(len(fruits)):
#        if(i%2==0):
#            print(Fore.RED + fruits[i])
#        else:
#            print(Fore.GREEN + fruits[i])
#application()

#def Error():
#    raise Exception("give inter value")
#
#def Application(name=None):
#    if name is None:
#        Error()
#    else:
#        print(name)
#   
#Application()

#def Error():
#    raise Exception("Give integer value")
#
#def Application(name=None):
#    if name is None:
#        Error()
#    else:
#        print(name)
#
#Application()   
        
        
#num = 1234
#rev = 0
#
#while num > 0:
#    digit = num % 10         
#    rev = rev * 10 + digit   
#    num = num // 10   #delete last digit in given the number  # // is a floor division operator      
#
#print("Reversed number:", rev)


#num = 12345
#
#r = num // 10
#
#print(r)

import json

chai = {'name':'lemon tea'
        ,'age':'12'
        ,'quality':'good'}

json_data = json.dumps(chai)
print(json_data)