lst=[11,6,11,34,6,23,5,9,9,9,21,89,21,21,287,4,4,4,12,4]

#st=set(lst)
#ls=list(st)
#print(ls)

lst1=[]

for i in lst:

    if i not in lst1:

        lst1.append(i)

print(lst)
print(lst1)
