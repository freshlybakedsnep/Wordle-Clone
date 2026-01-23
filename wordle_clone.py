import tkinter as tk
from tkinter import ttk
from random import randint as rand

keyboardscreen = ['QWERTYUIOP', 'ASDFGHJKL', 'ZXCVBNM']
box_colors = {'correct':('#90EE90', ), 'misplaced':('#FFED29', ), 'incorrect':('#808080', '#FF7F7F')}
wrongGuessMessages = ['Nice try ^^', 'Good guess but...', 'ehh-', 'o.o']
data, wordlist = open('words.txt', 'r'), list()
for line in data:   wordlist.append(line.strip())
allowedAttempts = 6

mainWindow = tk.Tk()
mainWindow.title('Wordle Game (Scuffed)'), mainWindow.resizable(False, False)
mainWindow.geometry(f'300x{allowedAttempts*21 + 170}')

guessArea = ttk.Frame(mainWindow)
displayArea = ttk.Frame(mainWindow)
hintsArea = ttk.Frame(mainWindow)
hintsMatrix = ttk.Frame(hintsArea)
hintsKeys = ttk.Frame(hintsArea)

guessUser = tk.StringVar()
messageDisplay, messageSecret, attemptCounter = tk.StringVar(), tk.StringVar(), tk.IntVar()
hintsGuess = []
for y in range(allowedAttempts):
    hintsGuess.append([])
    for x in range(5): hintsGuess[y].append(tk.StringVar())
keyboardRows = [[],[],[]]
for row in range(3):
    for key in range(len(keyboardscreen[row])): keyboardRows[row].append(tk.StringVar(value=keyboardscreen[row][key]))

verifyButton = ttk.Button(guessArea, text="Verify", command=lambda: verifyWord((guessUser.get().upper())))
playAgButton = ttk.Button(guessArea, text="Play Again", command=lambda: startGame())
inputArea = ttk.Entry(guessArea, textvariable=guessUser, justify='center')
inputArea.grid(row=0)

displayAttempt = ttk.Label(displayArea, textvariable=attemptCounter).grid(row=0)
displaySecretW = ttk.Label(displayArea, textvariable=messageSecret).grid(row=1)
displayMessage = ttk.Label(displayArea, textvariable=messageDisplay).grid(row=2)

guessArea.pack(side="bottom")
displayArea.pack(side='top')
hintsMatrix.pack(side='top'), hintsKeys.pack(side='bottom'), hintsArea.pack(side='top')

def startGame():
    inputArea.bind('<Return>', (lambda x: verifyWord((guessUser.get()).upper())))
    global secretWord, guessLetter
    secretWord = wordlist[rand(0, len(wordlist)-1)].upper()
    print(secretWord)
    guessLetter = {'correct': set(), 'misplaced': set(), 'incorrect': set()}

    attemptCounter.set(allowedAttempts)
    guessUser.set(""), messageDisplay.set("Keyboard isn't interactive. You can't click it"), messageSecret.set("The Secret Word is: ?????")
    playAgButton.grid_forget()
    verifyButton.grid(row=1)
    inputArea.state(['!disabled']), inputArea.focus_set()

    for y in range(allowedAttempts):
        for x in range(5):
            hintsGuess[y][x].set("   ")
            hintBox = ttk.Label(hintsMatrix, textvariable=hintsGuess[y][x], anchor='center')
            hintBox.grid(row=y, column=x, pady=1, padx=1)
            hintBox.config(background='white', width=3)
    for y in range(3):
        for key in range(len(keyboardRows[y])):
            keyboardKey = ttk.Label(hintsKeys, textvariable=keyboardRows[y][key], anchor='center')
            keyboardKey.grid(row=y, column=key, pady=1)
            keyboardKey.config(background='white', width=3)

def endGame():
    inputArea.unbind('<Return>')
    playAgButton.grid(row=2)
    verifyButton.grid_forget()
    inputArea.state(['disabled'])
    messageSecret.set("The Hidden Word is " + secretWord)

def verifyWord(word, ineligible=False):
    if any((letter.isalpha() == False) for letter in word):     text, ineligible = 'Letters only ><', True
    elif len(word) != 5:                                        text, ineligible = "5 letters min/max '''", True
    elif word.lower() not in wordlist:                          text, ineligible = 'Word does not exist!', True
    inputArea.focus_set()
    if ineligible:
        messageDisplay.set(text)
        return
    guessUser.set(''), messageDisplay.set(wrongGuessMessages[rand(0, len(wrongGuessMessages)-1)])
    plot(word, allowedAttempts-attemptCounter.get())
    addHint()
    attemptCounter.set(attemptCounter.get()-1)
    if word != secretWord:
        if attemptCounter.get() < 1:    messageDisplay.set('You Lose :<'), endGame()
    else:   messageDisplay.set('You Win! :D'), endGame()

def plot(guess, attemptNum):
    secretLetters = dict()
    for letter in secretWord:
        if letter not in secretLetters:     secretLetters[letter] = 1
        else:                               secretLetters[letter] +=1
    for index, letter in enumerate(guess):
        hintBox = ttk.Label(hintsMatrix, textvariable=hintsGuess[attemptNum][index], anchor='center')
        hintBox.grid(row=attemptNum, column=index, pady=1),         hintsGuess[attemptNum][index].set(letter)
        if letter not in secretWord:    hintBox.config(background=box_colors['incorrect'][1], width=3), guessLetter['incorrect'].add(letter)
        elif letter == secretWord[index]:
            hintBox.config(background=box_colors['correct'][0], width=3),       guessLetter['correct'].add(letter)
            guessLetter['incorrect'].difference_update(guessLetter['correct']), guessLetter['misplaced'].difference_update(guessLetter['correct'])
            secretLetters[letter] -= 1
        else:
            for item in range(len(secretWord)):
                if letter == secretWord[item]:
                    if secretLetters[letter] > 0 and guess[item] != letter:
                        hintBox.config(background=box_colors['misplaced'][0], width=3), guessLetter['incorrect'].difference_update(guessLetter['misplaced'])
                        if letter not in guessLetter['correct']:    guessLetter['misplaced'].add(letter)
                        secretLetters[letter] -= 1
                        break
                    else:
                        hintBox.config(background=box_colors['incorrect'][1], width=3)
                        if letter not in guessLetter['correct'] and letter not in guessLetter['misplaced']: guessLetter['incorrect'].add(letter)

def addHint():
    for group, letters in guessLetter.items():
        for y in range(3):
            for letter in letters:
                if letter in keyboardscreen[y]:
                    x = keyboardscreen[y].index(letter)
                    keyboardKey = ttk.Label(hintsKeys, textvariable=keyboardRows[y][x], anchor='center')
                    keyboardKey.grid(row=y, column=x, pady=1)
                    keyboardKey.config(background=box_colors[group][0], width=3)

startGame()
mainWindow.mainloop()