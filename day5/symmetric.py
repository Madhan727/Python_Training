arr = [[1, 2, 3],
       [2, 4, 5],
       [3, 5, 6]]

num=len(arr)

is_symmetric=True

for i in range(num):
    for j in range(num):
        if(arr[i][j]!= arr[j][i]):
            is_symmetric=False
            break
    if not is_symmetric:
        break

if is_symmetric:
    print("Symmetric")

else:
    print("Not Symmetric")