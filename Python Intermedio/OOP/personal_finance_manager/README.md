# Personal Finance Manager

## Overview

Personal Finance Manager is a desktop application developed in Python that allows users to manage their personal finances by recording income and expenses, organizing transactions into categories, and monitoring wallet balances.

The application uses FreeSimpleGUI for its graphical user interface and JSON files for data persistence.

## Features

- Register income and expenses.
- Create and manage transaction categories.
- Assign transactions to wallets.
- Track wallet balances automatically.
- Validate transaction amounts and available funds.
- Save and restore financial data using JSON files.
- Display transaction history through a graphical interface.

## Technologies

- Python 3
- FreeSimpleGUI
- JSON
- Unittest

## Project Structure

```text
personal_finance_manager/
│
├── data/
│   ├── categories.json
│   ├── transactions.json
│   └── wallets.json
│
├── docs/
│   └── flowchart.pdf
│
├── tests/
│   ├── test_category.py
│   ├── test_financial_manager.py
│   ├── test_transaction.py
│   └── test_wallet.py
│
├── .gitignore
├── interface.py
├── logic.py
├── main.py
├── persistance.py
└── README.md
```

## Installation

1. Clone or download this repository.
2. Make sure Python 3 is installed.
3. Install the required dependency:

```bash
python3 -m pip install FreeSimpleGUI
```

## How to Run

From the project root directory, execute:

```bash
python3 main.py
```

## Running Tests

To execute the unit tests, run:

```bash
python3 -m unittest discover -s tests -v
```

The project currently includes 16 unit tests covering the main application classes and financial operations.

## Data Persistence

The application stores information in JSON files:

- `categories.json`: stores transaction categories.
- `wallets.json`: stores wallet information.
- `transactions.json`: stores registered financial transactions.

Data is restored automatically when the application starts.

## Documentation

The project's flowchart is available in the `docs/` directory.

## Author

Developed as a Python programming project.