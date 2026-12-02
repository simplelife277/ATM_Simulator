# 🏧 ATM Simulator – Python Mini Project

## 📌 Project Overview

The **ATM Simulator** is a beginner-friendly Python project that simulates basic ATM banking operations. It allows users to check their account balance, deposit cash, withdraw money, and exit the application through a simple menu-driven interface.

This project was developed as part of my **20-Day Python Mini Project Challenge** to improve my Python programming and problem-solving skills.

## ✨ Features

- 💰 **Check Balance** – View your current account balance.
- 💵 **Cash Deposit** – Deposit money into your account.
- 🏧 **Cash Withdrawal** – Withdraw money from your account.
- ⚠️ **Input Validation** – Prevents invalid amounts and non-numeric inputs.
- 🚫 **Insufficient Balance Check** – Prevents withdrawals exceeding the available balance.
- 🔄 **Continuous Menu** – Allows users to perform multiple transactions.
- 🚪 **Exit Option** – Safely exit the ATM application.

## 🛠️ Technologies Used

- Python 3
- While Loop
- Conditional Statements (if, elif, else)
- User Input (`input()`)
- Exception Handling (`try-except`)
- Arithmetic Operators
- F-Strings

## 📂 Project Structure

```text
ATM-SIMULATOR/
│
├── main.py
└── README.md
```

## ▶️ How to Run

**Step 1:** Clone this repository.

```bash
git clone https://github.com/your-username/ATM-SIMULATOR.git
```

**Step 2:** Navigate to the project folder.

```bash
cd ATM-SIMULATOR
```

**Step 3:** Run the Python program.

```bash
python main.py
```

## 💻 Sample Output

```text
==================================================
          ATM SIMULATOR
==================================================

----------- ATM MENU ----------------
1. Check Balance
2. Cash Deposit
3. Cash Withdraw
4. Exit
----------------------------

Enter your choice(1-4): 1

Your current balance: Rs. 5000.00

Enter your choice(1-4): 2
Enter a Deposit Amount: 2000

Cash Deposit successful
Update balance: Rs. 7000.00

Enter your choice(1-4): 3
Enter a Withdraw Amount: 1000

Cash Withdraw successful
Remaining balance: Rs. 6000.00

Enter your choice(1-4): 4

Thank You for using our ATM
Have a good day!
```

## 📚 Python Concepts Learned

Through this project, I practised:

- Managing data using variables.
- Building menu-driven applications.
- Using `while True` loops.
- Applying conditional logic.
- Handling invalid user inputs with `try-except`.
- Performing deposit and withdrawal calculations.
- Implementing basic banking validations.

## 🚀 Future Improvements

- Add PIN authentication.
- Store transaction history.
- Add multiple user accounts.
- Save account balance using file handling.
- Implement a transaction receipt.

## 👨‍💻 Author

**Saravanan T.**

Python Developer | Django Developer | Aspiring Software Engineer

⭐ If you like this project, don't forget to star the repository!

---

**Challenge:** 20-Day Python Mini Project Challenge  
**Day:** 05 / 20  
**Project:** ATM Simulator  
**Status:** Completed ✅