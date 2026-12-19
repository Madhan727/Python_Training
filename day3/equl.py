lst=[1,1,1,1,1]
left=0
right=0

for i in range(len(lst)):
    left=sum(lst[:i])

    right=sum(lst[i+1:])

    if(left==right):
        print(i)
        break

else:
    print(-1)