print("VOTE ELIGIBLITY TEST")
Age=int(input("Enter Your Age: "))
if Age<0:
    print("Invalid Input")
    print("Please Enter Correct Value")
elif (Age<=18) and (Age>=101):
    print("You are not eligible to vote.")
else:
    print("You are eligible to vote.")
print("Thank You")
