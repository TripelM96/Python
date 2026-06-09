# print("Welcoe to the rollercoster")
# height = int(input("What is your height in cm?"))

# if height > 120:
#     print("You can ride the rollercoaster")
# else:
#     print("Sorry you have to grow taller before you can ride")

###################################################################

#Modulo Operator
print(10 % 3)

#Odd or Even 
number_check = int(input("What is your number you want to check"))

if number_check % 2 == 0:
    print("Even")
else:
    print("Odd")

###################################################################

#Nested If/Else
print("Welcome to the rollercoster")
height = int(input("What is your height in cm?"))

if height >= 120:
    print("You can ride the rollercoaster")
    age = int(input("What is your age"))
    if age <= 18:
        print("Please pay $7")
    else:
        print("Pelase pay $12")
else:
    print("Sorry you have to grow taller before you can ride")

###################################################################

#If / Elif / ELse

print("Welcome to the rollercoster")
height = int(input("What is your height in cm?"))

if height >= 120:
    print("You can ride the rollercoaster")
    age = int(input("What is your age"))
    if age <= 12:
        print("Please pay $7")
    elif age <= 18:
        print("Please pay $7")
    else:
        print("Pelase pay $12")
else:
    print("Sorry you have to grow taller before you can ride")

###################################################################

#Multiple If

print("Welcome to the rollercoster")
height = int(input("What is your height in cm?"))
bill = 0

if height >= 120:
    print("You can ride the rollercoaster")
    age = int(input("What is your age"))
    if age <= 12:
        bill = 5
        print("Child tickets are $5")
    elif age <= 18:
        bill  = 7
        print("Youth tickets are $7")
    else:
        bill = 12
        print("Adult tickets are $12")
    
    wants_photo = input("Doyou want to have a photo take ? (Y/N)")
    if wants_photo == "y":
        bill = bill + 3   # == bill +=3
    
    print(f"Your final bill is ${bill}")
else:
    print("Sorry you have to grow taller before you can ride")