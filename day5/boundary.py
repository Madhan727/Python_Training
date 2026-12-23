arr = [[1, 2, 3, 4],
       [5, 6, 7, 8],
       [9, 10, 11, 12],
       [13, 14, 15, 16]]

# Boundary Elements in Matrix

m=len(arr)
n=len(arr[0])

for i in range (m):
    for j in range(n):
        if(i==0 or i==m-1 or j==0 or j==n-1):
            print(arr[i][j] , end=" ")

        else:
            print(" ",end=" ")

    print()

# hallow Square

for i in range(5):
        for j in range(5):
            if(i==0 or i==5-1 or j==0 or j== 5-1):
                print("*",end=" ")
            else:
                print(" ",end=" ")

        print()
