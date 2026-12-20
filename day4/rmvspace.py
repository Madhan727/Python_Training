sent=list(map(str,input("Enter Sentence: ").split()))

# print("".join(sent))


result=""

for word in sent:
    if word != " ":
        result+=word

print(result)

