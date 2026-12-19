

print("Operatiosns:\nabs\nround\npow\nmax\nmin")

opt=input("Enter operations had to be done ").lower()
n1=float(input("Enter number 1 "))

match opt:
    case "abs":
        print(f"Absolute value of {n1} is ",abs(n1))
    case "round":
        print(f"round of {n1} is ",round(n1))
    case "pow":
        n2=float(input("Enter exponent "))
        print(f"power by {n2} is ",pow(n1,n2))
    case "max":
        n2=float(input("Enter number 1 "))
        n3=float(input("Enter number 1 "))
        n4=float(input("Enter number 1 "))
    
        print(f"max of {n1,n2,n3,n4} is ",max(n1,n2,n3,n4))
    case "min":
        n2=float(input("Enter number 1 "))
        n3=float(input("Enter number 1 "))
        n4=float(input("Enter number 1 "))
            
        print(f"min of {n1,n2,n3,n4} is ",min(n1,n2,n3,n4))
    case "sum":
        n2=float(input("Enter number 1 "))
        n3=float(input("Enter number 1 "))
        n4=float(input("Enter number 1 "))
            
        print(f"sum of {n1,n2,n3,n4} is ",sum(n1,n2,n3,n4))

