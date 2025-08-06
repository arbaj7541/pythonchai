#fruits = ['apple','banana', 'cherry', 'mango']
#
#for i, f in enumerate(fruits):
#   print(i,f)
#
#y = enumerate(fruits)
#print(list(y))



file = open('youtube.txt', 'w')
#
try:
    file.write('chai aur code')
finally:
    file.close()
    
with open('youtube.txt', 'w') as file:
    file.write('chai aur code')