examScore = int(input("Enter your exam score"))
if 90 <= examScore <= 100:
    print("Grade: A")
elif 80 <= examScore <= 89:
    print("Grade: B")
elif 70 <= examScore <= 79:
    print("Grade: C")
elif 0 <= examScore < 70:
    print("Grade: FAIL")
else:
    print("Invalid score: Please enter a number between 0 and 100")