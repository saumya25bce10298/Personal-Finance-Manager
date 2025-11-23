# Expense Tracker (Python CLI)

## Overview
A command-line based personal finance tracker that allows users to deposit money, withdraw funds, view balance, and view transaction history. All financial data is stored persistently using local text files.

The goal of this project is to demonstrate practical application of programming concepts: modularity, file handling, user interaction, and error handling.

---

## Features
- Deposit funds with optional note  
- Withdraw funds with balance validation  
- View current balance  
- View transaction history  
- Input validation  
- Error handling and custom exceptions  
- Persistent local storage  
- Modular code structure  

---

## Objectives
- Build a functional real-world CLI application  
- Practice modular Python development  
- Utilize file-based storage  
- Apply OOP concepts  
- Produce project-level documentation  

---

## Technologies Used
- Python 3  
- Standard Python libraries:
  - dataclasses
  - datetime
  - os

(No external packages required.)

---

## Project Structure
expense_tracker_cli/
├─ main.py # Program entry point
├─ cli.py # Command-line interface layer
├─ services.py # Business logic & validation
├─ storage.py # File persistence operations
├─ models.py # Dataclass model for transaction objects
├─ README.md
└─ statement.md

Automatically created during execution:
balance.txt
transactions.txt


---

## Installation & Running

### Using PyCharm
1. Open this project folder in PyCharm  
2. Open `main.py`  
3. Click **Run**

### Using Command Line

python main.py

---

## Example CLI Session

-------- MENU --------

Deposit

Withdraw

View Balance

Transaction History

Exit

Enter choice: 1
Enter deposit amount: 500
Enter note (optional): pocket money
Deposited ₹500. New Balance: ₹500

---

## Storage Format

### File: balance.txt  
Contains current balance:
500

### File: transactions.txt  
Each line contains:

timestamp | type | amount | balance_after | note

Example:
2025-02-10T15:21:44|DEPOSIT|300|300|pocket money

---

## Architecture
CLI (cli.py)
↓
Service Layer (services.py)
↓
Storage Layer (storage.py)
↓
File System

---

## Functional Modules
- Deposit handling  
- Withdrawal handling  
- Balance management  
- Transaction logging  
- User input processing  
- CLI-driven interface  

---

## Non-Functional Requirements

| Requirement | Implementation |
|------------|----------------|
| Usability | Clean CLI prompts & menu structure |
| Reliability | Safe read/write operations, auto file creation |
| Maintainability | Code organized into logical modules |
| Efficiency | Minimal CPU & memory usage |
| Error Handling | Custom exception classes |
| Auditability | Transactions logged with timestamps |

---
 


