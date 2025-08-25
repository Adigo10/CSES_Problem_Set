string = input()
count = 1
count_max = 1
l=[]

for _,char in enumerate(string):
    l.append(char)
    
del char
del string
    
for i in range(len(l)):
    for j in range(i,len(l)-1):
        if(l[i]==l[j]):
            count+=1
    if(count>count_max):
        count=count_max
        
print(count_max)