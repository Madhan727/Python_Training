num=int(input("Enter number to be checked: "))

# if(num==1 ):
#    print("composite Number")
# elif( num==2):
#     print("prime Number")

# else:
#     size=(int(num**0.5))+1
#     for i in range(2,size):
#         if(num%i==0):
#             print("Not Prime")
#             break

#     else:
#         print("Prime Number")

for i in range(2,num+1):
    size=(int(i**0.5))+1
    for j in range(2,size):
            if(i%j==0):
               
                break
    
    else:
        print(i)
    
