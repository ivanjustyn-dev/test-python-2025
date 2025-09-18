
grade = int(input("What is your grade? "))

if grade >= 90:
    print("Your grade is A")
    if grade >=90 and grade < 95:
        print("You are close to A+")
elif grade >= 80 and grade <90:
    print("Your grade is B")
elif grade > 70 and grade < 80:
    print("Your grade is C")
elif grade >= 70:
    print("Your grade is D")
elif grade < 70 and grade >= 0:
    print("You failed!")
else:
    print("Invalid grade")
