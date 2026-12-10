#GPA_Calculator.py

"""This program will Calculate a student's GPA based on the information they enter"""

class Course:
    
    def __init__(self, name, credit, grade):
        self.name = name.upper()
        self.credit = credit
        self.grade = grade.upper()
        
        
        
    @property
    def grade(self):
        return self._grade
    @grade.setter
    def grade(self, grade):
        if not (grade == "A" or grade == "B" or grade == "C" or grade == "D" or grade == "F" ):
            raise ValueError("Enter a Valid Letter Grade: A,B,C,D, or F")
        self._grade = grade.upper()
        
    @property
    def credit(self):
        return self._credit
    @credit.setter
    def credit(self, credit):
        if not (0 <= credit):
            raise ValueError("Credits must be a positive integer")
        self._credit = credit
        
        
    def __repr__(self):
        return (f"{self.name}, {self.grade}, {self.credit} credits")
    
    
    def getPoints(self):
        if self.grade == "A":
            points = 4 * self.credit
            return points
        if self.grade == "B":
            points = 3 * self.credit
            return points
        if self.grade == "C":
            points = 2 * self.credit
            return points
        if self.grade == "D":
            points = 1 * self.credit
            return points
        if self.grade == "F":
            points = 0 * self.credit
            return points
        
        
def calculateGPA(points, credit):
    GPA = total_points / total_credits
    print(f"Your GPA is {GPA:.2f}")
        

courseNum = int(input("How many courses did you take? "))
if not courseNum >= 0:
    raise ValueError("Enter a Positive Integer")
    
counter = 1
gradesList = []
total_points = 0
total_credits = 0



for courses in range(courseNum):
    name = input(f"What is the name of course {counter}? ")
    grade = input("What grade did you get? ")
    credit = int(input(f"How many credits is course {counter}? "))
    print()
    
    course = Course(name, credit, grade)
    
    gradesList += [grade]
    total_credits += credit
    points = course.getPoints()
    total_points += points
 
    counter += 1
    
gradesList.sort()

print("Your grades in order are: ")
for grade in gradesList:
    print(grade)
    
calculateGPA(points, credit)
    



















        