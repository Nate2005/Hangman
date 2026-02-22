import random

hangman = ["  O  ", "./|\\.", "./ \\."]
alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k',
            'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
words = ['rainbow', 'computer', 'science', 'programming',
         'python', 'mathematics', 'player', 'condition',
         'reverse', 'water', 'board', 'geeks']

def drawHangman() -> None:
    for i in range(len(hangman)):
        print(f'{hangman[i]}')
    print()

def updateHangman(wrongGuesses: int) -> None:
    if wrongGuesses == 1:
        hangman = ["  O  ", "./|\\.", "./ \\"]
    elif wrongGuesses == 2:
        hangman = ["  O  ", "./|\\.", "/ \\"]
    elif wrongGuesses == 3:
        hangman = ["  O  ", "./|\\", "/ \\"]
    elif wrongGuesses == 4:
        hangman = ["  O  ", "/|\\", "/ \\"]
    elif wrongGuesses == 5:
        hangman = ["  O  ", "/|\\", "/ "]
    elif wrongGuesses == 6:
        hangman = ["  O  ", "/|\\", " "]
    elif wrongGuesses == 7:
        hangman = ["  O  ", "/|", " "]
    elif wrongGuesses == 8:
        hangman = ["  O  ", "|", " "]

def printAlphabet() -> None:
    for i in range(10):
        print(f'{alphabet[i]} ', end='')
    print()
    for i in range(10, 20):
        print(f'{alphabet[i]} ', end='')
    print()
    print('    ', end='')
    for i in range(20, 26):
        print(f'{alphabet[i]} ', end='')
    
    print()

def updateAlphabet(guess: str) -> None:
    ...

def printPlaceholder(placeholder: str) -> None:
    print(f'{placeholder}')
    print()

# Need to use .replace(), can't do on placeholder because placeholder = '____'
# Use slicing!!
def updatePlaceholder(word: str, placeholder: str, guess: str):
    newPlaceholder = ""
    for i in range(len(word)):
        if word.find(guess) > 0:
            newPlaceholder += guess
        newPlaceholder += placeholder[i]
    return newPlaceholder

def randomWord() -> str:
    return random.choice(words)

def checkForGameOver(word: str, placeholder: str, wrongGuesses: int) -> bool:
    if wrongGuesses == 8:
        print(f'Sorry. You have ran out of guesses. The word was "{word}"')
        return True
    if placeholder.find('_') == -1:
        print("Congrats! You have found the word!")
        return True
    return False
    

def main() -> None:
    wrongGuesses = 0
    word = randomWord()
    placeholder = "_"*len(word)

    drawHangman()
    printAlphabet()
    printPlaceholder(placeholder)

    while True:
        guess = input("Guess a character: ")
        placeholder = updatePlaceholder(word, placeholder, guess)

        if word.find(guess) > 0:
            print(f'Congrats! {guess} isin the word!')
        else:
            wrongGuesses += 1
            updateHangman(wrongGuesses)
            print(f'Sorry. There is no {guess} in the word.')

        updateAlphabet(guess)
        drawHangman()
        printAlphabet()
        printPlaceholder(placeholder)

        if checkForGameOver(word, placeholder, wrongGuesses):
            return

main()