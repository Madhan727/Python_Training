sentence=list(map(str,input().split()))
sent="".join(sentence)


count=[]

for i in sent:
    if(i in count):
        print(i)
        break
    else:
        count+=i