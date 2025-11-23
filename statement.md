# Expense Tracker – Project Statement (CLI Version)

## 1. Problem Statement
Students and individuals often lose track of their small daily expenses. Without a simple tracking system, it becomes difficult to know how much money has been spent, how much is left, and what the money was spent on. There is a need for an extremely lightweight, offline, and intuitive solution for personal expense tracking.

---

## 2. Scope of the Project

### In Scope:
- Single-user CLI-based expense tracking
- Core financial operations: deposit & withdrawal
- Running balance tracking
- Persistent storage of transactions using text files
- Clear and clean command-line UI
- Validation and error handling

### Out of Scope:
- Multi-user login system  
- Data visualization or graphs  
- Cloud backup / online sync  
- Use of external database systems  

---

## 3. Target Users
- Students tracking pocket money  
- Individuals managing basic expenses  
- Beginners learning financial discipline  
- Users who prefer offline tools  

---

## 4. High-Level Features

1. **Deposit Money**
   - User inputs amount + optional note
   - System increases balance
   - Transaction is saved with timestamp

2. **Withdraw Money**
   - User inputs amount + optional note
   - System checks sufficient funds
   - Balance decreases if valid, else error message

3. **Balance Display**
   - User can check current balance anytime

4. **Transaction History**
   - User can view all transactions in chronological order
   - Each entry includes time, type, amount, balance after, and note

5. **Error-proof Input Handling**
   - Preventing invalid or negative inputs
   - Preventing withdrawal larger than total balance

---

## 5. Functional Requirements Mapping

| Functional Requirement | Implementation |
|---|---|
| Data Input & Processing | CLI input for deposit / withdraw |
| Transaction Logging | Saved to `transactions.txt` |
| Persistent Storage | `balance.txt` + `transactions.txt` |
| Reporting | CLI transaction history view |
| User Workflow | Menu-driven process |

---

## 6. Non-Functional Requirements Implementation

| NFR | Implementation |
|---|---|
| Usability | Clean command-line interaction |
| Reliability | Auto file creation & safe data handling |
| Maintainability | Modular code (cli, services, storage, models) |
| Efficiency | Lightweight text storage |
| Error Handling Strategy | Custom exceptions & stability checks |
| Logging & Monitoring | Timestamped transaction recording |

---

## 7. Architecture Summary

CLI → Service Layer → Storage Layer → Filesystem

- `cli.py` handles user interaction  
- `services.py` handles validation & business logic  
- `storage.py` handles persistence  
- `models.py` defines data structure  

---

## 8. Workflow Diagram (CLI)

Start
↓
Show Menu
↓
User Chooses Operation
↓
Validate Amount
↓
┌───────────Deposit────────────┐
│ Increase Balance │
│ Record Transaction │
└───────────────────────────────┘
OR
┌────────────Withdraw───────────┐
│ Check Balance │
│ If insufficient → error │
│ Else reduce balance │
│ Record Transaction │
└───────────────────────────────┘
↓
Show confirmation
↓
Return to menu

---

## Conclusion
This project successfully implements a functional expense-tracking system using Python and demonstrates practical programming, modular architecture, user interaction through CLI, data persistence, and validation principles.
