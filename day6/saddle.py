arr = [[1, 2, 3],
       [4, 5, 6],
       [3, 6, 9]]

m=len(arr)
n=len(arr[0])
is_saddle=False

for i in range(m):
    min_val=min(arr[i])

    for j in range(n):
        if(arr[i][j]==min_val):

            is_max=True
        

            for k in range(m):
                if(arr[k][j]>min_val):
                    is_max=False
                    break

            if is_max:
                print(f"saddle point is {arr[i][j]}")
                is_saddle=True
                break


    if is_saddle:
            break
if not is_saddle:
    (print("There is no saddle point"))
    




   