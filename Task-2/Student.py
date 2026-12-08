''' This script calculates the student average,student pass status and displays the student details'''
def avg_of_marks(marks):
    numeric_marks=list(map(float,marks))
    return sum(numeric_marks)/len(numeric_marks)
def status_of_student(marks):
    status=list(filter(lambda m:m<=40,marks))
    return "Passed" if len(status)==0 else "Failed"
def student_details(name,rollno,marks):
    print(f"Student name: {name}")
    print(f"Student roll no: {rollno}")
    print(f"Student marks: {marks}")
    print(f"Average marks:{avg_of_marks(marks):.2f}")
    print(f"Student status:{status_of_student(marks)}")




