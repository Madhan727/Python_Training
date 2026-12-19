digit=int(input("Enter digit to be summed"))

sum=0
while(digit !=0):
        sum+=digit%10
        digit//=10

print(sum)
