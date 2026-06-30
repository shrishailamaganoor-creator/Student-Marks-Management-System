import sys

print("="*62)
print( """ marks""" )
print("="*62)
s ={}
while True:
    ask = input("IF you want to enter a studrnts marks and detail!: yes / no\n{").lower().strip()
    if ask in ["yes","y"]:
        name = (input("Enter your name:"))
        marks = int(input("Enter your marks:"))
        s.update({name: marks})
    elif ask in["no","n"]:
         if len(s) == 0:
             print("No student data entered. Program ended.")
             sys.exit()
         print("Thankyou,the program has been ended")
         break
       
print(s)
print("="*62)
print( """Average""" )
print("="*62)
try:
    print("Average:", sum(s.values()) / len(s))
except ZeroDivisionError:
        print("invalied")

print("="*62)
print( """num of failures""" )
print("="*62)  

m = []

for marks in s.values():
    m.append(marks < 35)

print(m.count(True))

 
print("="*62)
print( """Maximum,and Minimum """ )
print("="*62)
try:
    print("Class highest score")
    h = max(s.values())
    print(h)

    for name, marks in s.items():
        if marks == h:
            print(name,"scored",marks)

except ValueError:
    print("There are no entries in the lisq")

print("Class lowest score")

try:
    print(min(s.values()))

except ValueError:
    print("There are no entries in the list")
print('thankyou')
