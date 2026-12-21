sent=list(map(str,input().split()))

short_word=sent[0]

for i in range(1,len(sent)):
    if(len(sent[i])<len(short_word)):
        short_word=sent[i]

   

print(short_word)



