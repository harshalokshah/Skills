str1="SD2JAIN"
print("String is : ",str1)
dict1=dict()

for i in str1:

    dict1[i]=i


for j in dict1:
    print(j,':',list(dict1.keys()).index(j))

