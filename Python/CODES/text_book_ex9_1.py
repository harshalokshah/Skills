str1='SD2JAIN'

print("The String is : ",str1)

dict1=dict()

le=len(str1)

lst=list(str1)

for i in range(1,le+1):

    dict1.update({lst[i-1]:i-1})

print(dict1)
