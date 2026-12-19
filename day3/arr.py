arr=[1,0,3,4,0,6,5]
arranged=[]

# for i in arr:
#     if i==0:
#         arr.append(i)
#         arr.remove(i)
#     else:
#         continue

# print(arr)

for i in arr:
    if (i!=0):
        arranged.append(i)

while(len(arranged)<len(arr)):
            arranged.append(0)
print(arranged)


    