#FINAL PROJECT

#Tip calculator
print("Welcome to the tip calculator!")
total_bill = float(input("What was the total bill? $"))
tip = int(input("How much tip would you like to give? 10, 12 or 15? "))
people_split = int(input("How many people to split the bill? "))

bill_with_tip = tip / 100 * total_bill + total_bill

result = (total_bill + tip) / people_split

print(f"Each person should pay ${round(result, 2)}")

############################################################################