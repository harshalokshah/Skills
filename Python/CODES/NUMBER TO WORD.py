num=input("Enter Any Number: ")

num_pat={0:'Zero',1:'One',2:'Two',3:'Three',4:'Four',5:'Five',6:'Six',7:'Seven',8:'Eight',9:'Nine'}

result=''

for i in num:
    Key=int(i)
    value= num_pat[Key]

    result=result+' '+value

    
print("The Number Is: ",num)
print("The Result Is: ",result)
