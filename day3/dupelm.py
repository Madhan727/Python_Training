elements=list(map(int,input("Enter values : ").split()))
duplicate=[]

for element in elements:
    if(elements.count(element)>1 and element not in duplicate):
        duplicate.append(element)
        
    else:
        continue

print(duplicate)