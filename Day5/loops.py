# fruits = ["Apple", "Banana", "Cherry"]

# for fruit in fruits:
#     print(fruit)
#     print("I like " + fruit)

#####################################################

students_scores = {150, 142, 133, 128, 155, 149, 146, 150, 130, 149,45,89,67,34,23,56,78,90}

# total_exam_score = sum(students_scores)

# sum = 0
# for score in students_scores:
#     sum += score
# print(sum)

max_score = 0

for score in students_scores:
    if score > max_score:
        max_score = score

print(max_score)