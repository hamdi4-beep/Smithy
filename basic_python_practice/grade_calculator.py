def check_grade_from_percentage():
    grade = float(input("What percentage did you get? "))
    if grade >= 90:
        print("You get an A")
    elif grade <90 and grade >=80:
        print("You get a B")
    elif grade <80 and grade >=70:
        print("You get a C")
    elif grade <70 and grade >=60:
        print("You get a D")
    else:
        print("You got an F")

def check_grade():
    score = int(input("What score did you get? "))
    total_score = int(input("What is the total possible score? "))

    percentage = (score / total_score) * 100
    return percentage

input_type = input("Hello! Welcome to Letter Grade Calculator! Would you like to enter your test score or percentage? "
                   "(please input test score or percentage): ")


if input_type.lower() == "test score":
    percentage = check_grade()
    print(percentage)
    check_grade_from_percentage()
elif input_type.lower() == "percentage":
    check_grade_from_percentage()