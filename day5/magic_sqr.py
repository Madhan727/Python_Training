arr=[[1,1,1],
     [1,1,1],
     [1,1,1]]

num=len(arr)

magic = sum(arr[0])
is_magic=True

for i in range(num):
    if(sum(arr[i])!= magic):
        is_magic=False
        break


if is_magic:
    for j in range(num):
        col=0
        for i in range(num):
            col+=arr[i][j]
        if(col!= magic):
            is_magic=False
            break
if is_magic:
    diag1=0
    diag2=0
    for i in range(num):
        

        diag1+=arr[i][i]
        diag2+=arr[i][num-i-1]
    if(diag1 != magic or diag2 != magic):
            is_magic=False
            

if is_magic:
    print("Magic Square")
else:
    print("Not Magic Square")


    
