# python-console-arcade-game
Console-based Python arcade game featuring event loop logic, state management and data persistence.

![Gameplay Demo](assets/demo.gif)

##Requirements

- **OS:** Windows (uses 'msvcrt' for real-time key input and 'os.system("cls")' to clear the console)
- **Python:** 3.x (standard library only. No external 'pip' required)

## How to Run

Open a terminal in the 'PythonGame' directory and run:

```bat
py PythonGame.py
```

## Controls

- W/A/S/D: Move up, left, down, and right across the 20x20 grid
- Menus: Follow the on-screen prompts to start, choose level difficulty, or retry

## Project Structure

```text
PythonGame/
├── README.md
├── PythonGame.py
├── score.csv
└── assets/
    └── demo.gif
```

## Quick Tips Before Starting

* **Specific Symbols:** P - Player Icon (Blue), ❑ - Moveable spaces (White), X - Goal to reach (Yellow), E - Enemy Icon (Red), ☒ - Non-moveable spaces (Magenta/Purple)
* **Last Check 'score.csv':** Make sure 'score.csv' is present in the folder with a valid starting value. Usually '0' if the download is fresh otherwise the value is the highest score from previous game/s played.
