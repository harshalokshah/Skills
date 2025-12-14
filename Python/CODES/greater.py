num1=int(input("Enter Num1 Value : "))
num2=int(input("Enter Num2 Value : "))
num3=int(input("Enter Num3 Value : "))

if num1>num2 and num1>num3:
    print(num1," is Largest Value")

elif num2>num1 and num2>num3:
    print(num2," is Largest Value")

elif num1==num2 and num2==num3:
    print("All The Values are Same")

else:
    print(num3," is Largest Value")
