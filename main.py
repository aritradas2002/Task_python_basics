import random
#The computer randomly selects a number and the player has to guess it

print("Minimum number of the range:")
#Take minimum value of the range
min=int(input())
print("Maximum number of the range:")
#Take maximum value of the range
max=int(input())
#Initialized the variable
guess_number=0
#select the random number from computer
Randomnumber=random.randint(min,max)
#Allow multiple attempt until find the correct number
while guess_number!=Randomnumber:
    print("Player's guess number:")
    # guess the number
    guess_number = int(input())
    # check all the conditions
    if guess_number==Randomnumber:
        print("You guessed the correct number:", Randomnumber)
    elif guess_number>Randomnumber:
        print("Too high")
    elif guess_number<Randomnumber:
        print("Too low")


#The player has to unscramble a jumbled word from the words mentioned in the list
words = ['python', 'javascript', 'java', 'automation', 'pytest','guvi','selenium']
#take random word from the list
originalword=random.choice(words)
# Scrambled word
jumbled = ''.join(random.sample(originalword, len(originalword)))
print("Jumbled word:", jumbled)

# Sort scrambled word
sorted_jumbled = sorted(jumbled)

# Check match in list
for word in words:
    if sorted(word) == sorted_jumbled:
        print("Unscrambled word is:", word)
        break
else:
    print("No matching word found")
#Initialized the word
Guess_word=""
#Multiple attempt until find original word
while Guess_word!=originalword:
    Guess_word=input("Guess word:")
    if Guess_word==originalword:
        print("You guessed the correct word:", Guess_word)
    else:
        print("Not matched with original word")







