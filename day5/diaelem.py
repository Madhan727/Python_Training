mat1=[[1,1,1],
     [2,2,2],
     [3,3,4]]
mat=[]
n=int(input("Enter number of rows : "))
for i in range(n):
    row=list(map(int,input().split()))
    mat.append(row)

print (mat)
for i in range(len(mat)):
    print("The diagonal elements of matrix",mat[i][i])
    
        