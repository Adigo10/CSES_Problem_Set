n = int(input())
x=list(map(int, input().split()))    
m = int((n*(n+1))/2) - sum(x)
print(m)