arr = [[1, 2, 3],
       [4, 5, 6],
       [7, 8, 9]]

m=len(arr)
n=len(arr[0])

for j in range(n):
    if(j%2==0):

        for i in range(m):
            print(arr[i][j],end=" ")
    else :
        for i in range(m-1,-1,-1):
            print(arr[i][j],end=" ")
        
