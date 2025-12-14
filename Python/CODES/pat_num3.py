num=int(input("Enter Any Number : "))

for i in range(num,0,-1):
    for j in range(1,i+1):
        print(j,end='')
    print()

#Output:
Enter Any Number : 5
12345
1234
123
12
1
