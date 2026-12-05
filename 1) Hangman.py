import random

#Selection of random secret word

secret_words=["apple","house","friend","table","pen","bicycle"]
word=random.choice(secret_words)


#Adding the elements of secret word in the list

print("The secret word is a,",len(word),"letter word")
word_list=[]

n=0
while n<len(word):
    word_list.append(word[n])
    n += 1

#Actual guessing

user_guess=[]
i=0
while i <= 52:
    user_choice=input("enter a letter:")

    if user_choice in word_list:
        print("Found at:",(word_list.index(user_choice)+1))
        i += 1
        user_guess.append(user_choice)
        

    else:
        print("try again")
        i += 1


#Final Output

print("Your word is this now write it correctly",user_guess)


final_user_word=input("Enter the Correct word:")
if final_user_word in secret_words:
    print("Correct Word !!!",final_user_word)
    print("Thank you for playing.")

else:
    print("Wrong guess")
