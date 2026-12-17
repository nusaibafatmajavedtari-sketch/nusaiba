print("Python read the student blueprint")

class student:
    school = "sunrise school"
    grade = 10
    print("class variable grade:", grade)

anna= student()
ryan= student()
print("anna ia a ", type(anna))

print("anna's school:", anna.school ,"| ryan's grade:", ryan.grade)
new_grade = int(input("New class grade? "))

student.grade = new_grade
print("After changing the class grade: anna", anna.grade ,"| ryan", ryan.grade)

anna.grade = 12
print("anna", anna.grade, "| ryan ", ryan.grade, "| student", student.grade)