print("*" * 30)
print("         PALINDROME CHECKER       ")
print("*" * 30)
is_running = True
while is_running :
    word = input("Enter the word (0 for Exit ): ").upper()
    if word == "0":
        is_running = False
    else:
        word = word.replace(" ", "")
        word2 = word[::-1]
        print(word2)
        print(word)

        if word== word2:
            print("The Given Word is Palindrome")
        else:
            print("Given Word is not Palindrome")