print("student marks analyzer".upper())

passed_students=[]
failed_students=[]

for j in range(5):
    print(f"\nStudent  {j+1}")
    name = input("enter student name: ")
    marks = []

for i in range(5):
 mark = int(input(f"enter subject {i + 1} marks: "))
 marks.append(mark)

total = sum(marks)
average = total / len(marks)

print("student name:", name)
print("total marks:", total)
print("average:", average)

if average >= 35:
    result = "pass"
    passed_students.append(name)
else:
    result = "fail"
    failed_students.append(name)
    

print("Result:", result)

print("Passed students:", passed_students)
print("Failed students:", failed_students)
