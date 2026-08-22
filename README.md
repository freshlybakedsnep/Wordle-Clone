# Wordle Game (Scuffed)
A small, single-file Wordle-like game implemented in Python using tkinter. This project was created as a final project for CMSC 11 during the First Semester of AY 2025–2026 and provides a simple GUI for guessing a secret 5-letter word from a local word list.

## Features
- Classic Wordle gameplay: guess a 5-letter secret word with up to 6 attempts.
- GUI built with Python's tkinter and ttk:
  - 6x5 guess grid showing letters for each attempt.
  - On-screen keyboard display (visual only, not clickable).
  - Remaining attempts counter and message area.
  - "Verify" button and Enter key support to submit guesses.
  - "Play Again" button to restart after win/loss.
- Word validation against a local `words.txt` file (words must exist in that list).
- Letter feedback coloring:
  - Green for correct letter in the correct position.
  - Yellow for misplaced letter (right letter, wrong position).
  - Gray/red for incorrect letters.
- Tracks keyboard letter states (correct / misplaced / incorrect) and updates keyboard colors accordingly.
- No third-party dependencies; uses the Python standard library only.

## Project structure
- `wordle_clone.py` — Main program (single-file implementation).
- `words.txt` — Plain text file with allowed words (one per line). Must be present in the same directory as `wordle_clone.py`.

## Requirements
- Python 3.x
- tkinter (on some systems you may need to install the `python3-tk` package)
- `words.txt` placed next to `wordle_clone.py` (lowercase words expected)

## Quick start
1. Ensure Python 3 and tkinter are installed. On Debian/Ubuntu: `sudo apt-get install python3 python3-tk`.
2. Place `words.txt` in the same directory as `wordle_clone.py`.
3. Run:
   `python wordle_clone.py` in console or `wordle_clone.py` directly.

4. Gameplay:
   - Type a 5-letter guess into the input field and press Enter or click "Verify".
   - The UI updates the current guess row and colors boxes to indicate correctness.
   - A visual keyboard reflects known letter states.
   - After the game ends, click "Play Again" to start a new round.

## Program behavior details
- Input handling:
  - Input is normalized to uppercase for display, and validation checks the lowercase form against `words.txt`.
  - Non-letter or wrong-length entries produce a message and do not consume an attempt.
- Attempts:
  - The game starts with a default of 6 attempts. Attempts decrement only after a valid guess.
- Debug behavior:
  - The secret word is printed to the console for debugging (`print(secretWord)`) — remove it to hide answers.
- UI:
  - The on-screen keyboard is visual only; keys are not clickable.
  - Hints and keyboard use `ttk.Label` widgets and background color changes to show feedback.

## Known limitations
- Non-interactive keyboard: on-screen keys are not clickable — mouse input is not supported.
- Background color with ttk: `ttk.Label` does not always accept `background` in every theme/platform; colors can be invisible on some systems.
- Hard dependency on `words.txt`: the program will fail on startup if `words.txt` is missing or malformed.
- Secret word printed to console (debug output) exposes the answer.
- Fixed to 5-letter words and 6 attempts. Changing word length or attempt count requires modifying the code.
- No persistent statistics, achievements, or saved game state.
- Resource & memory management:
  - The `words.txt` file is opened at startup and never explicitly closed.
  - The UI recreates label widgets each game/guess rather than reusing or destroying existing widgets; repeated restarts can cause memory growth and UI churn.
  - Efficiency issues — the game runs fine for short sessions, but long-running or frequently restarted use may show degraded responsiveness.

## Potential issues to watch for
- If `words.txt` contains uppercase words or extra whitespace, validation using `word.lower()` may misbehave — ensure `words.txt` is lowercase and trimmed.
- Using `ttk` widgets and calling `.config(background=...)` may not change appearance on some platforms — colors might not show.
- Event binding is handled in start/end game functions; mishandling bind/unbind could accumulate handlers (current flow works but is fragile).

## Developer notes
- Secret word selection:
  `secretWord = wordlist[rand(0, len(wordlist)-1)].upper()`
- To hide the secret word in console, remove or comment out `print(secretWord)` in `startGame()`.
- Colors are defined in the `box_colors` dictionary near the top of `wordle_clone.py`.
- The program expects a 5-letter wordlist; adapt code if you want variable word lengths.
