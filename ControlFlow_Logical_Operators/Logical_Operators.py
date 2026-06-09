print("Welcome to the rollercoster")
height = int(input("What is your height in cm? "))
bill = 0

if height >= 120:
    print("You can ride the rollercoaster")
    age = int(input("What is your age: "))
    if age <= 12:
        bill = 5
        print("Child tickets are $5")
    elif age <= 18:
        bill  = 7
        print("Youth tickets are $7")
    elif age >= 45 and age <=55:
        bill = 0
        print("Your tickets are free")
    else:
        bill = 12
        print("Adult tickets are $12")
    
    wants_photo = input("Doyou want to have a photo take ? (Y/N)")
    if wants_photo == "y":
        bill = bill + 3   # == bill +=3
    
    print(f"Your final bill is ${bill}")
else:
    print("Sorry you have to grow taller before you can ride")