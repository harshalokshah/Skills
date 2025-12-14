#Q1. Write a program to find the number of times an element occurs in the list

lst=[1,2,3,4,2,3,4,1,2,3]

count=0

for i in lst:

    if i==3:
        count=count+1

print(i,'is : ',count)
