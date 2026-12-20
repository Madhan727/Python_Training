s="anagram"
t="nagara"

freq={}
if len(s)!= len(t):
        print(False)
        
else:
            for char in s:
                if(char in freq):
                    freq[char]+=1
                else:
                    freq[char]=1

            for char in t:
                if char not in freq:
                    print(False)

                freq[char]-=1
                if freq[char]<0:
                    print(False)
            print(True)
                
