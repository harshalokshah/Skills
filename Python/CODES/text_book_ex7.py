lst=[23,2,45,56,2,78,9,6,41]

print("The List is : ",lst)

pos = int(input("Enter Position : "))

del lst[pos-1]

print("The Final List is : ",lst)

print("Delete By Value")

val = int(input("Enter Value To Be Deleted : "))

lst.remove(val)

print("Deleted Value List : ",lst)
