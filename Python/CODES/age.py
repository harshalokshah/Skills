age=int(input("Enter Your Age : "))
if age<0:
    print("Invalid Input")
elif (age>=18) and (age<=100):
    print("You are eligible to Vote")
else:
    print("You are not eligible")
