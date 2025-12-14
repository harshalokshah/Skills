st=input("Enter Any String : ")

dict1={}

for i in st:
    if i in dict1:
        dict1[i]=dict1[i]+1

    else:
        dict1[i]=1

for j in dict1:
    print(j,':',dict1[j])
