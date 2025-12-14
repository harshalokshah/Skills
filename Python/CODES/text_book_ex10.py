n=int(input("Enter no of elements : "))

dict1=dict()

for i in range(n):

    name=input("Enter Name : ")
    phone = int(input("Enter Number : "))

    dict1[name]=phone

print(dict1)

#Q.1.Display the Name and Phone number for all your friends.

print("Name \t Number")

for i in dict1:

    print(i,"\t",dict1[i])

#Q.2.Add a new key-value pair in this dictionary and display the
    #modified dictionary

print("Adding New Value :\n")

name=input("Enter Name : ")
number=int(input("Enter Number : "))

dict1[name]= number

print("Name \t Number")

for i in dict1:

    print(i,"\t",dict1[i])

#Q.3.Delete a particular friend from the dictionary

print("Deleting Friend By Name :")

name=input("Enter Friend's Name : ")

if name in dict1:

    del dict1[name]

else:

    print(name,'is not in dictionary')

print("Name \t Number")

for i in dict1:

    print(i,"\t",dict1[i])

#Q.4. Modify the phone number of an existing friend

name=input("Enter Friend's Name : ")

if name in dict1:

    phone=int(input("Enter Phone Number : "))

    dict1[name]=phone

else:

    print(name,'is not in dictionary')

print("Name \t Number")

for i in dict1:

    print(i,"\t",dict1[i])

#Q.5.Check if a friend is present in the dictionary or not

name=input("Ener Friend's Name : ")

if name in dict1:

    print(name,"is in dictionary")

else:

    print(name,"is not in dictionary")

print("Name \t Number")

for i in dict1:

    print(i,"\t",dict1[i])


#Q.6.Display the dictionary in sorted order of names

print("Sorted Dictionary")

print("Name \t Number")

for i in sorted(dict1):

    print(i,"\t",dict1[i])
