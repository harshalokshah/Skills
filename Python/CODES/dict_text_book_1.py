#Dictionary Program

num=int(input("Enter the no. of Emplyees : "))

employee=dict() #Empty Dictionary

for i in range (num):
    name=input("Enter Name : ")
    salary=int(input("Enter Salary : "))

    employee[name]=salary

print("Employee_Name\tSalary")

for j in employee:
    print(j,'\t\t',employee[j])
