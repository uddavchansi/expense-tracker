# Expense Tracker

A simple command-line expense tracker built with Python. It allows users to record expenses, view their spending history, check totals by category, and delete entries.

I built this project to practise Python fundamentals, including functions, loops, exception handling, file handling, and working with JSON data.

## Features

- Add expenses with a description, category, and amount
- View all recorded expenses
- Calculate spending totals for each category
- Display the overall amount spent
- Delete expenses using their entry number
- Automatically save expenses to a JSON file
- Load previously saved expenses when the program starts

## How It Works

The program uses a simple menu to let users choose what they want to do.

Expenses are stored in a file called `expenses.json`. Whenever an expense is added or deleted, the file is updated. This allows the data to remain available even after the program is closed.

## Getting Started

**Requirements:** Python 3

1. Clone this repository.
2. Open the project folder.
3. Run the Python file:

```bash
python main.py
```

No external libraries are required. The project uses Python's built-in modules.

## Available Commands

| Command | Purpose |
| --- | --- |
| `add` | Add a new expense |
| `view` | View all recorded expenses |
| `summary` | View spending by category and the grand total |
| `delete` | Delete an expense using its entry number |
| `close` | Exit the program |

## Technologies Used

- Python
- JSON
- File Handling

## Future Improvements

- Add dates to individual expenses
- Allow decimal amounts
- Add monthly expense summaries
- Improve input validation and the user interface

## Project Status

This is a personal learning project built to practise Python programming and basic data persistence using JSON.