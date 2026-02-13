# student_result.py

# Input student details
name = input("Enter student name: ")

maths = int(input("Enter Maths marks: "))
science = int(input("Enter Science marks: "))
english = int(input("Enter English marks: "))

# Validate marks
if (maths < 0 or maths > 100 or
    science < 0 or science > 100 or
    english < 0 or english > 100):
    
    print("Invalid marks entered")
    
else:
    # Calculate total and percentage
    total = maths + science + english
    average = total / 3

    # Determine pass/fail
    if maths < 40 or science < 40 or english < 40:
        status = "FAIL"
    else:
        status = "PASS"

    # Display results
    print("\nStudent Name:", name)
    print("\nTotal Marks:", total)
    print("\nPercentage: {:.2f}".format(average))
    print("\nStatus:", status)

    # Assign grade if passed
    if status == "PASS":
        if average >= 75:
            grade = "A"
        elif average >= 60:
            grade = "B"
        else:
            grade = "C"

        print("\nGrade:", grade)
