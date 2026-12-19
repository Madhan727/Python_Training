arr=list(map(int,input().split()))
result=[]
power=2

for i in arr:
    result.append(pow(i,power))
print(result)

print("the quotient and remainder of 4/3 is ",divmod(4,3))