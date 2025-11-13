def get_grade(score):
    if score >= 90:
        print("Grade: A")
    elif score >= 80:
        print("Grade: B")
    elif score >= 70:
        print("Grade: C")
    elif score >= 60:
        print("Grade: D")
    else:
        print("Grade: F")


get_grade(95)   # A
get_grade(82)   # B
get_grade(76)   # C
get_grade(61)   # D
get_grade(40)   # F
