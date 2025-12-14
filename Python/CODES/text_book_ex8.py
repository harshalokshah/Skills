#Q.8. Write a Python program to find the highest 2 values in a dictionary.

from collections import Counter

dict1={'Amit':89,'Kamal':56,'Aditya':78,'Vraj':99,'Needish':88}

cnt=Counter(dict1)

high=cnt.most_common(2)

print("Dictionary : ",dict1)

print("Key\tValue")

for i in high:

    print(i[0],':',i[1])
