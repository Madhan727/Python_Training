words=input().split()
frequency={}
summa={}
for word in words:
   if word in frequency:
      continue
   else:
    count=words.count(word)
    frequency[word]=count
print(frequency)

# can alsp count by counter by importing counter from collection package


