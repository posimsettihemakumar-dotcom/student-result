class Student:
    def __init__(self,name,roll_no,m1,m2,m3):
        self.name=name
        self.roll_no=roll_no
        self.m1=m1
        self.m2=m2
        self.m3=m3
    def total_marks(self):
        return self.m1+self.m2+self.m3
    def percentage(self):
        return self.total_marks()/3
    def grade(self):
        p=self.percentage()
        if p>=90:
            return "A"
        elif p>=75:
            return "B"
        elif p>=60:
            return "C"
        elif p>=50:
            return "D"
        elif p>=40:
            return "E"
        else:
            return "F"
    def display(self):
        print("\n ----student results----")
        print("Name  :",self.name)
        print("Roll_no :",self.roll_no)
        print("Total_marks :",self.total_marks())
        print("Percentage  :",self.percentage())
        print("Grade  :",self.grade())
name=input("enter a name :")
roll_no=input("enter a roll_no :")
m1=int(input("enter a m1 marks :"))
m2=int(input("enter a m2 marks :"))
m3=int(input("enter a m3 marks :"))
if m1<35 or m2<35 or m3<35:
    print("\n Result :Fail!")

else:    
    s=Student(name,roll_no,m1,m2,m3)
    s.display()
        
        
