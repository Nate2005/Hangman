import random

alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k',
            'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
words = ['rainbow', 'computer', 'science', 'programming',
         'python', 'mathematics', 'player', 'condition',
         'reverse', 'water', 'board', 'geeks']

def drawHangman(hangman: list) -> None:
    for i in range(len(hangman)):
        print(f'{hangman[i]}')
    print()

def updateHangman(wrongGuesses: int) -> None:
    if wrongGuesses == 1:
        return ["  O  ", "./|\\.", "./ \\"]
    elif wrongGuesses == 2:
        return ["  O  ", "./|\\.", " / \\"]
    elif wrongGuesses == 3:
        return ["  O  ", "./|\\", " / \\"]
    elif wrongGuesses == 4:
        return ["  O  ", " /|\\", " / \\"]
    elif wrongGuesses == 5:
        return ["  O  ", " /|\\", " / "]
    elif wrongGuesses == 6:
        return ["  O  ", " /|\\", " "]
    elif wrongGuesses == 7:
        return ["  O  ", " /|", " "]
    elif wrongGuesses == 8:
        return ["  O  ", "  |", " "]
    else:
        return ["  O  ", "./|\\.", "./ \\."]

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
    for i in range(26):
        if alphabet[i] == guess:
            alphabet[i] = ' '
            break

def printPlaceholder(placeholder: str) -> None:
    print(f'{placeholder}')
    print()

def updatePlaceholder(word: str, placeholder: str, guess: str):
    replacedLetters = 0
    newPlaceholder = ''
    for i in range(len(word)):
        if word[i] == guess:
            newPlaceholder = placeholder[:i] + guess + placeholder[i + 1:]
            placeholder = newPlaceholder
            replacedLetters += 1

    if replacedLetters == 0:
        return replacedLetters, placeholder
    return replacedLetters, newPlaceholder
    
def randomWord() -> str:
    return random.choice(words)

def checkForGameOver(word: str, placeholder: str, wrongGuesses: int) -> bool:
    if wrongGuesses == 8:
        print(f'Sorry. You have ran out of guesses. The word was "{word}"')
        return True
    elif placeholder == word:
        print(f'Congrats! You guessed the word!')
        return True
    return False
    

def main() -> None:
    hangman = ["  O  ", "./|\\.", "./ \\."]
    wrongGuesses = 0
    guesses = set()
    word = randomWord()
    placeholder = "_"*len(word)

    drawHangman(hangman)
    printAlphabet()
    printPlaceholder(placeholder)

    while True:
        guess = input("Guess a character: ")
        if guess in guesses:
            print(f'You have already guessed {guess}. Try again.')
            continue
        guesses.add(guess)

        replacedLetters, placeholder = updatePlaceholder(word, placeholder, guess)

        if replacedLetters > 0:
            print(f'Congrats! {guess} is in the word {replacedLetters} times!')
        else:
            wrongGuesses += 1
            print(f'Sorry. There is no {guess} in the word.')

        updateAlphabet(guess)
        hangman = updateHangman(wrongGuesses)

        drawHangman(hangman)
        printAlphabet()
        printPlaceholder(placeholder)

        if checkForGameOver(word, placeholder, wrongGuesses):
            return

main()