class student:
    school = "sunrise schoool"

    def introduction(self):
        """a method: function inside class. slef is the object it is called on"""
        return "Hi, iam a student at " + self.school

    def details(self):
        return f"my name is {self.name} and i study in grade {self.grade}."

anna = student()                                           
anna.name = input("Student name? ")                                
anna.grade = int(input("Grade? "))                                     
print(anna.introduction())
print(anna.details())
print(student.details(anna))   

ryan = student()
ryan.name = "Ryan"
ryan.grade = 9
print(ryan.details())
