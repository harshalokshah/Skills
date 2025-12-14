print("THE GREATEST NUMBER CHECK")
num1= float(input("Enter First Value: "))
num2= float(input("Enter Second Value: "))
num3= float(input("Enter Third Value: "))
if num1>num2 and num1>num3:
    print(num1," is the greatest value.")
elif num1>num2 and num1==num3:
    print(num1," is the greatest value.")
elif num1>num3 and num1==num2:
    print(num1," is the greatest value.")
elif num2>num1 and num2>num3:
    print(num2," is the greatest value.")
elif num2>num3 and num2==num1:
    print(num2," is the greatest value.")
elif num2>num1 and num2==num3:
    print(num2," is the greatest value.")
elif num3>num1 and num3>num2:
    print(num3," is the greatest value.")
elif num3>num1 and num3==num2:
    print(num3," is the greatest value.")
elif num3>num2 and num3==num1:
    print(num3," is the greatest value.")
else:
    print("All are having equal values.")
print("Thank you")
