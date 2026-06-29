import random

word_bank=["drug","loser","complete","collapse","doll","twins","horizon","supercalifragilisticexpialidocious"]

secret=random.choice(word_bank)

guessedWord=['_ ']*len(secret)

integers=["0","1","2","3","4","5","6","7","8","9"]

guessedLetters=[]

attempts=6

def display_word_progess():
    print("\nThe Word is: " + "".join(guessedWord))

while attempts>0:
    display_word_progess()

    guess=input("Guess a letter(only one letter): ").lower()

    number_found=False

    for num in integers:
        if num in guess:
            attempts-=1
            print(f"Do not guess numbers only a letter! You have {attempts} attempts left!")
            number_found=True
            break
    if number_found==False:
        if len(guess)>1:
            attempts-=1
            print(f"Guess only one letter! You only have {attempts} attempts left")
        elif len(guess)==0:
            print(f"Guess Something please! You only have {attempts} attempts left")
        else:
            if guess in guessedLetters:
                attempts-=1
                print(f"This letter has already been guessed! You have {attempts} attempts left")
            elif guess in secret:
                for i in range(len(secret)):
                    if secret[i]==guess:
                        guessedWord[i]=guess
                        guessedLetters.append(guess)
                print("Good Guess!")
            else:
                attempts-=1
                print(f"Your Guess is wrong! You have {attempts} attempts left!")
        if "_ " not in guessedWord:
            print(f"Hooray! You won! The word was {secret}")
            break
    if "_ " in guessedWord and attempts==0:
        print(f"Womp! Womp! You lose! The word was {secret}")
