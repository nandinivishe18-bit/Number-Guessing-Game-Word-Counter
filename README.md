# Project 2: Number Guessing Game & Word Counter

## Project Overview
This project is a menu-driven Python application that combines a Number Guessing Game and a Word Counter tool. It is developed as part of the InternCircle Python Programming Virtual Internship.

## Features

### 1. Number Guessing Game
- Generates a random number between 1 and 100.
- Allows the player a maximum of 10 attempts.
- Displays hints such as Too High and Too Low.
- Validates user input.
- Calculates the final score.
- Tracks the player's best score.
- Provides an option to play again.

### 2. Word Counter
- Reads text from a file named `sample.txt`.
- Converts text into lowercase.
- Removes punctuation.
- Counts total and unique words.
- Displays the 10 most frequently used words.
- Handles missing files with a helpful error message.

## Scoring System

- Starting score: 100 points.
- Each incorrect guess: 10 points deducted.
- Correct guess: Player receives the remaining score.
- If all 10 attempts are used: Score becomes 0.
- The highest score is maintained during the program session.

## Technologies Used
- Python 3.12
- Visual Studio Code

## Python Concepts Used
- Random Module
- Functions
- While Loops
- Conditional Statements
- Exception Handling
- File Handling
- Dictionaries and Collections Counter
- String Manipulation
- Sorting and Word Frequency Analysis

## Project Structure

```text
Project_2_Number_Guessing_Word_Counter/
│
├── project2.py
├── sample.txt
├── README.md
│
└── screenshots/
    ├── game-output.png
    ├── word-counter-output.png
    └── main-menu.png
```

## How to Run

1. Download or clone this repository.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run the following command:

```bash
python project2.py
```

5. Select an option from the main menu.

## Sample File
The project uses `sample.txt` as its input file for word frequency analysis. Users can replace its content with any text they want to analyse.

## Project Purpose
Created as part of the InternCircle Python Programming Virtual Internship to practise random number generation, loops, scoring logic, file handling, text processing, and word frequency analysis.

## Learning Outcome
Developed practical understanding of Python programming concepts by building an interactive terminal-based game and a file-based word analysis tool.
