#Input
row=int(input("Enter Rows : "))

for i in range(row):
    for j in range(i+1):
        print("*",end='')
    print()


#Output
Enter Rows : 5
*
**
***
****
*****
