# Justin Shamin
# Hangman

import random
# randomly generate a word form a list of words
wordList = ["summer" , "dog" , "blake", "anemone", "computer", "saxphone", "food"]

randomNumber = random.randint(0, len(wordList) - 1)

word = wordList:[randomNumber]
found =[]

for i in range(len(word) ):
        found.append(False)


print("the random number was", randomNumber, "the word is," word)

while wrongGuesses < 3 and numFound < len(word):
    for i in range(len(word) ):
        if found[i] == True:
            print(word[i], " ", end = " ")
        else:
            print("_", end = " ")


    letterGuess = input("enter a letter\t")

    if letterGuess in word:
        for i in range(len(word) ):
            if letterGuess == word[i]:
                found[i] = True
        
    else:
        print(letterGuess, "is not in the word")
        
if wrongGuesses>= 3:
    print(" you lost the game the word is", word)
else:
    print( "congrats, you won the game in," numGuesses, "guesses"

# need to show letters when user gusses

# have the user enter a letter and see of that letter is in the word

# if it does belong we want to fill in the letter

# if guess does not belong guess = guess + 1

# if wrong too many times the game ends
