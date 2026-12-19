# arr=sorted(list(map(int ,list(input()))),reverse=True)[1]
# print(arr) #it prints the second largest number


arr=list(map(int,input().split()))

print(max(arr))
print(min(arr))


print(arr)
arr.sort()
print(arr)
print(arr[-2])

rev=list(reversed(arr))

print(rev)
print(rev[1])