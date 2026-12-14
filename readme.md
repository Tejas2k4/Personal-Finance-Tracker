# 💰 Personal Finance Calculator

A simple, beginner-friendly command-line program written in Python. It asks for your income, expenses and savings goal, then prints a clear financial breakdown: monthly and annual savings, saving rate, expense ratio, and how long it will take to reach your target.

**Author:** Tejas ([@Tejas2k4](https://github.com/Tejas2k4))

---

## ✨ Features

- Collects income details (salary, annual bonus, side income)
- Collects monthly expenses (rent, food, transport, utilities, entertainment)
- Calculates total monthly income and expenses
- Shows monthly savings, saving rate (%) and expense ratio (%)
- Compares your current savings against a target and shows the savings gap
- Tells you the monthly saving needed to hit your goal on time
- Estimates how many months it will take at your current saving pace
- Gives weekly, daily and annual views of income, expenses and savings

---

## 📋 Requirements

- Python 3.6 or higher
- No external libraries needed (uses only built-in Python functions)

Check your Python version:

```bash
python --version
```

---

## 🚀 How to Run

1. **Clone the repository**

   ```bash
   git clone https://github.com/Tejas2k4/personal-finance-calculator.git
   cd personal-finance-calculator
   ```

   Or simply download `app.py` and open a terminal in that folder.

2. **Run the program**

   ```bash
   python app.py
   ```

   On some systems (macOS/Linux) you may need:

   ```bash
   python3 app.py
   ```

3. **Answer the prompts** and read your report.

---

## 📖 User Guide

The program runs in three input stages. Enter **numbers only** (no currency symbols or commas) for every field except your name.

### Stage 1: Income Details

| Prompt | What to enter | Example |
|---|---|---|
| Enter your full name | Your name | `Tejas` |
| Enter your monthly salary | Take-home salary per month | `50000` |
| Enter your Annual bonus | Total bonus per year (`0` if none) | `60000` |
| Enter your monthly side income | Freelance or other monthly income (`0` if none) | `5000` |

### Stage 2: Expense Details

| Prompt | What to enter | Example |
|---|---|---|
| Enter your monthly rent | Rent or EMI per month | `15000` |
| Enter your monthly food budget | Groceries and eating out | `8000` |
| Enter your monthly transport cost | Fuel, metro, cabs, etc. | `3000` |
| Enter your monthly utility cost | Electricity, water, internet, phone | `4000` |
| Enter your monthly entertainment cost | Movies, subscriptions, hobbies | `3000` |

### Stage 3: Saving Goal

| Prompt | What to enter | Example |
|---|---|---|
| Enter your current savings | What you have saved so far | `20000` |
| Enter your Target saving | The amount you want to reach | `200000` |
| Enter your desired timeline | Months in which you want to reach the goal | `12` |

### Understanding the Output

| Section | What it tells you |
|---|---|
| **Income Breakdown** | Salary, monthly share of bonus (annual bonus ÷ 12), side income and total monthly income |
| **Expense Breakdown** | Each expense category and your total monthly expenses |
| **Savings & Analysis** | Monthly savings, saving rate (% of income saved), expense ratio (% of income spent) and annual saving potential |
| **Saving Goal Planning** | Savings gap, the monthly saving you need for your deadline, and the estimated months to reach the goal at your current pace |
| **Weekly & Daily View** | Income and expenses per week (monthly ÷ 4) and per day (monthly ÷ 30) |
| **Annual Overview** | Yearly income, expenses and estimated savings |

### How the Numbers Are Calculated

```
Monthly bonus            = Annual bonus / 12
Total monthly income     = Salary + Monthly bonus + Side income
Total monthly expenses   = Rent + Food + Transport + Utilities + Entertainment
Monthly savings          = Total monthly income - Total monthly expenses
Saving rate (%)          = (Monthly savings / Total monthly income) x 100
Expense ratio (%)        = (Total monthly expenses / Total monthly income) x 100
Savings gap              = Target savings - Current savings
Required monthly saving  = Savings gap / Timeline (months)
Estimated months to goal = Savings gap / Monthly savings
```

---

## 🖥️ Sample Run

```
==================================================
    PERSONAL FINANCE CALCULATOR
==================================================
Enter your full name :Tejas
Enter your monthly salary :50000
Enter your Annual bonus :60000
Enter your monthly side income :5000
Enter your monthly rent :15000
...
```

The program then prints the full breakdown described above.

---

## ⚠️ Known Limitations

- **Numbers only:** typing letters or leaving a field blank (for numeric prompts) will crash the program with a `ValueError`.
- **Division by zero:** a timeline of `0`, total income of `0`, or monthly savings of `0` will cause an error.
- **Negative savings:** if expenses exceed income, the "estimated months to reach goal" result will be negative and not meaningful.
- **Annual income** is calculated from salary only (it does not include bonus or side income).
- Weekly and daily figures are approximations (a month is treated as 4 weeks / 30 days).
- No currency symbol is shown; use whichever currency you like consistently.

---

## 🔮 Future Improvements

- Input validation and friendly error messages
- Currency formatting and rounding to 2 decimals
- Include bonus and side income in annual income
- Save reports to a file (CSV/PDF)
- Budget recommendations (e.g. the 50/30/20 rule)
- A GUI or web version

---

## 🤝 Contributing

Contributions, issues and suggestions are welcome. Fork the repo, create a branch, and open a pull request.

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

⭐ If you found this project helpful, consider giving it a star on GitHub!
