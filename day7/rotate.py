arr = [1, 2, 3, 4, 5]

count=10

k =count%len(arr)

for i in range(k):
    
    first=arr[0]

    for j in range(len(arr)-1):
        arr[j]=arr[j+1]

    arr[-1]=first
    print(arr)

if(k==0):
    print(arr)