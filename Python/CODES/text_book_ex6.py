#Q.6.Write a program to create a list of elements. Input an element
#from the user that has to be inserted in the list.Also input the
#position at which it is to be inserted.

n=int(input("Enter no of elements : "))
lst=[]

for i in range(n):
    el=int(input("Enter Value : "))
    lst.append(el)

print("The List is : ",lst)

pos=int(input("Enter Position : "))
pos1=pos-1

elm=int(input("Enter Value : "))

lst.insert(pos1,elm)

print("Final List is : ",lst)




