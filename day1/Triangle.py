size=int(input("Enter triangle size: "))

for i in range(1,size+1):
    for j in range(1,i+1):
        print("*",end="")

    print()



for i in range(size,0,-1):
    for j in range(1,i+1):
        print("*",end="")
    print()

for i in range(1,size+1):
        for k in range(i,size):
             print(" ",end="")
        for j in range(1,i+1):

            print("*",end="")
        print()


    