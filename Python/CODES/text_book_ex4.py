#Q-4. Write a program to read a list of n integers and find their median.

n=int(input("Enter no of elements : "))

lst=list()

for i in range(n):

    el=int(input("Enter Value : "))

    lst.append(el)

print("Original List : ",lst)

lst.sort()

print("Sorted List : ",lst)

le=len(lst)

print("Length of Elements : ",le)

if le%2!=0:

    med=le//2

    print(lst[med],"is the median value")

else:

    med1=lst[le//2]
    med2=lst[(le//2)-1]

    avg=(med1+med2)/2

    print(avg,"is the median value")


