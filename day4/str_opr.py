

opr=input("Operations: ").lower()

match opr:
    case "concat":
        word1=input("enter word 1: ")
        word2=input("enter word 2: ")
        print(word1+word2)
    case "length" :
        word1=input("enter word 1: ")
        print(f"length of word is {len(word1)}")
    case "split":

        sent=input("Enter sentence: ")
        print(sent.split())
    case "replace":
        sent=input("Enter sentence: ")
        word1=input("enter word wanted to replace : ")
        word2=input("enter replace word : ")
        print(f"replacement of word {word1} by {word2} is {sent.replace(word1,word2)}")

    case "tolowercase":
        sent=input("Enter sentence: ")
        print(f"{sent.lower()}")

    case "touppercase":
        sent=input("Enter sentence: ")
        print(f"{sent.upper()}")


