print("Welcome to Pyton Pizza Deliveries")
size = input("What size pizza do you want? S, M or L: ")
pepperoni = input("Do you want pepperoni on your pizza? (y/n)")
exta_cheeese = input("Do you want extra cheese? (y/n)")
bill = 0

if size == "S":
    bill += 15
elif size == "M":
    bill += 20
elif size == "L":
    bill += 25
else: 
    print("You typed the wrong inputs.")

if pepperoni == "y": 
    if size == "S":
        bill += 2
    else:
        bill += 3
if exta_cheeese == "y":
    bill += 1
    
print(f"Your final bill is : ${bill}.")