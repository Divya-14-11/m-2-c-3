class student:
    def __init__(self,name , age , grade):
        self.name=name
        self.age=age
        self.grade=grade
    def displayinformation(self):
        print(f"MY NAME IS {self.name} MY AGE IS {self.age} AND I STYDU IN GRADE {self.grade}")
student1=student("divya",15,9)
student1.displayinformation()