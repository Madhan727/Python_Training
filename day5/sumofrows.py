mat=[[1,1,1],
     [2,2,2],
     [3,3,3]]

for i in range(len(mat)):
    length=sum(mat[i])

    print(f"the sum of row {i+1} is ",length)