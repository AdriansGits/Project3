# Name:Adrian Jaime
# Period: PM
# Student Performance Analyzer
print("========================================")
print("    STUDENT PERFORMANCE ANALYZER")
print("========================================")
student_name = input("What is the student's name?")

grade_level = int(input("What grade level is the student in?"))

student_average = int(input("What is the student's assignment average?"))

quiz_average = float(input("What is the student's quiz average?"))

test_average = float(input("What is the student's test average?"))

attendance = float(input("What is the student's attendance percentage?"))

assignment_amounts = int(input("How many missing assignments does the student have?"))


def calculate_grade (student_average, quiz_average, test_average):
    overall_grade = (student_average * .30) + (quiz_average * .30) + (test_average * .40)
    return overall_grade

overall_grade = calculate_grade(student_average, quiz_average, test_average)
print("YEEEEEE", str(overall_grade))
print("Overall grade:" + str(overall_grade))

def letter_grade(overall_grade):
    if overall_grade >= 90:
        return "A"
    elif overall_grade >= 80:
        return "B"
    elif overall_grade >= 70:
        return "C"
    elif overall_grade >= 60:
        return "D"
    else:
        return "F"
print("Letter Grade:" + str(letter_grade(overall_grade)))

def attendance_status(attendance):
    if attendance >= 95:
        return "Excellent Attendance"
    elif attendance <= 94.99:
        return "Good Attendance"
    elif attendance <= 89.99:
        return "Attendance warning"
    else:
        return "Poor attendace"
print("Attendance Status:" + str(attendance_status(attendance)))

def assignment_status(assignment_amounts):
    if assignment_amounts == 0:
        return "Excellent"
    elif assignment_amounts <= 2:
        return "Good"
    elif assignment_amounts <= 4:
        return "Warning"
    else:
        return "Critical"
print("Assignments Status:" + str(assignment_status(assignment_amounts)))

def check_eligibility(overall_grade, attendance, assignment_amounts):
    if overall_grade >= 70:
        if attendance >= 90:
            if assignment_amounts <= 2:
                print("Academic Eligibility: Eligible")
                print("Student passed all three requirements.")
            else:
                print("Academic Eligibility: NOT ELIGIBLE")
                print("Reason: Too many missing assignments.")
        else:
            print("Academic Elibility: NOT ELIGIBLE")
            print("Reason: Attendance is too low")
    else:
        print("Academic Elgibility: NOT ELIGIBLE")
        print("Reason: overall grade is too low")
str(check_eligibility(overall_grade, attendance, assignment_amounts))
def check_high_honors(overall_grade, attendance, assignment_amounts):
    if overall_grade >= 90:
       if attendance >= 95:
           if assignment_amounts == 0:
               print("High Honors: YES")
           else:
               print("High Honors: NO")
               print("Reason: Student has missing assignments.")
       else:
           print("High Honors: NO")
           print("Reason: Attendance requirement not met.")
    else:
        print("High Honors: NO")
        print("Reason: Grade requirement not met.")

str(check_high_honors(overall_grade, attendance, assignment_amounts))
def check_good_standing(overall_grade, attendance):
   if overall_grade >= 70 and attendance >= 90:
       print("Good standing: YES")
   else:
       print("Good standing: NO")

str(check_good_standing(overall_grade, attendance))
def check_support(overall_grade, attendance):
   if overall_grade < 70 or attendance < 80:
       print("Additional support: RECOMMENDED")
   else:
       print("Additional support: NOT NEEDED")

str(check_support(overall_grade, attendance))
def grade_level_message(grade_level):
   if grade_level == 9:
       print("Welcome to your first year Freshman!!")
   elif grade_level == 10:
       print("One year down, 3 more to go!!!")
   elif grade_level == 11:
       print("3 out of 4?, you can do this!!!")
   elif grade_level == 12:
       print("Home Stretch, YOU CAN DO THIS!!!")
   else:
       print("Invalid grade level.")

str(grade_level_message(grade_level))
def strongest_category(student_average, quiz_average, test_average):
   if student_average >= quiz_average and student_average >= test_average:
       print("Strongest Category: Assignments")
   elif quiz_average >= student_average and quiz_average >= test_average:
       print("Strongest Category: Quizzes")
   else:
       print("Strongest Category: Tests")

str(strongest_category(student_average, quiz_average, test_average))


print()
print("========================================")
print("            STUDENT SUMMARY")
print("========================================")
print()
print("Student name: ", student_name)
print("Grade Level: ", grade_level)
print()
print("The Assignment Average:", student_average)
print("The Quiz Average:", quiz_average)
print("The Test average:", test_average)
print("The Attendance:", attendance)
print("The Missing assignments:", assignment_amounts)

print("========================================")