n=int(input("Enter no. of elements : "))
lst1=list()
lst_p=list()
lst_n=list()

for i in range(n):
    elm=int(input("Enter Element : "))
    lst1.append(elm)

print("First List : ",lst1)

for i in lst1:
    if i>0:
        lst_p.append(i)

    elif i<0:
        lst_n.append(i)

print("Positive List : ",lst_p)
print("Negavite List : ",lst_n)
