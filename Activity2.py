code={"Codingal":2,"is":2,"best":2,"for":2,"coding":1}
count=0
k=0
for i in code.values():
    if i==2:
        count+=1
    elif i==1:
        k+=1
    
print("The dictionary is :", code)
print("Frequency of 2 is :", count)
print("Frequency of 1 is :", k)