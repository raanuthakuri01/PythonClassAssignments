#Student Id details:
print("Student Details data")
Identity_No = int(input("Stident Id :"))
Student_Name = input("Student Name :").strip().title()

#Check the length of Student name
Name_Check = len(Student_Name)>10
Birth_year = int(input("Birth year:"))
Age = 2026-Birth_year

print("Students details:")
print(f"Student id :{Identity_No}"),
print(f"Student name :{Student_Name}"),
print(f"Length of student more than 10 is {Name_Check} "),
print(f"Student age:{Age}")

