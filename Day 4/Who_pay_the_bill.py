import random

friends = ["Alice", "Bob", "Charlie", "David", "Eve"]

random_pay_bill = random.choice(friends)
print(f"{random_pay_bill} is going to pay the bill today.")

##############################################################

print(random.choice(friends))

##############################################################

random_index = random.randint(0,4)
print(friends[random_index])
