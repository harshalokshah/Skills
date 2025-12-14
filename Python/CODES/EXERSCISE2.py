n=int(input("Enter Number Of Element: "))

lst1=[]
lst2=[]
lst3=[]

for i in range(n):
    elm=int(input("Enter Element: "))
    lst1.append(elm)

print("Original List: ",lst1)

for i in lst1:

    if i<0:
        lst2.append(i)

    elif i>0:
        lst3.append(i)

    else:
        print("The Number Is Zero")

print("Positive List: ",lst2)
print("Negative List: ",lst3)

        
