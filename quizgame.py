import random
print("#"*40)
print("           PYTHON QUIZ GAME           ")
print("#"*40)
guesses= []
question_no = 0
score = 0
questions = [("Who is the Father of Computer ?"),
             ("Which of the lnaguage written in binary code ?"),
             ("Which of the following is not characteristic of computer ?"),
             ("Which of the following can access the server ?"),
             ("Which of the following is not the type of computer code")]

options= [("A.James Goslin" , "B.Charles Babbage" ,"C.Dennis Richie","D.Bjarne"),
          ("A.Pascal" , "B.Machine language" ,"C.C","D.C#"),
          ("A.Versatility" , "B.Accuracy" ,"C.Diligence","D.I.Q"),
          ("A.Web Client" , "B.User" ,"C.Web Browser","D.Web Server"),
          ("A.EDIC" , "B.ASCII" ,"C.BCD","D.EBCDIC")
          ]
answers = ("B","B","D","A","A")
             
compute= random.choice(questions)
for question in questions :
     print("-----------------------------------------------------")
     print(question)
     for option in options[question_no] :
          print (option)
     
     guess = input("Enter (A , B , C , D):").upper()
     guesses.append(guess)
     
     if guess == answers[question_no]:
          score +=1
          print("CORRECT")
     else:
           print("INCORRECT")
           print(f"{answers[question_no]} is the correct answer")
     question_no += 1

print("===============================================")
print("||                   RESULT                  || ")
print("===============================================")

print("answers :", end ="")

for answer in answers:
     print(answer,end =" ")
print()
     
print("guesses :",end="")
for guess in guesses:
        print(guess ,end=" ")
print()

print("-----------------------------")
print(f"Your Score is { score } ")

if score == 4 or score == 5 :
    print("Great Job ")
elif score == 2 or score ==3:
    print("Good Effort !")
else :
    print("Keep Prcaticing")

print("-----------------------------")


             
             