def one(n):
    
    while(n!=1):
        print(n, end=" ")
        if (n%2==0):
            n=int(n/2)
            continue
        else:
            n=1+(n*3)
            continue
    
    print(1)
        
n = int(input())
one(n)