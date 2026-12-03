# PAYMOD-Payroll-System
# PAYMOD – Modular Payroll Processing System

A modular Python payroll application designed with separation of concerns for HR, Finance, and Reporting teams.

## Module Dependency Diagram

```text
                  +-------------------+
                  |      main.py      |
                  | (User Input &     |
                  |  Flow Control)    |
                  +---------+---------+
                            |
            +---------------+---------------+
            |               |               |
            v               v               v
   +----------------+ +-------------+ +-------------+
   | allowances.py  | |deductions.py| |  payslip.py |
   | (HRA & Travel) | | (PF & Prof. | | (Formatting |
   |                | |     Tax)    | |  & Display) |
   +----------------+ +-------------+ +-------------+
```

## How to Run
```bash
python main.py
```

## Sample Output (Basic Salary: ₹30,000)

```text
=== PAYMOD Payroll System ===
Enter Employee Name: Rohan Sharma
Enter Basic Salary (Rs.): 30000

--------------------------------------------
             MONTHLY PAYSLIP
--------------------------------------------
Employee Name       : Rohan Sharma
--------------------------------------------
EARNINGS
  Basic Salary      : Rs.   30000.00
  HRA (40%)         : Rs.   12000.00
  Travel Allowance  : Rs.    1600.00
--------------------------------------------
Gross Salary        : Rs.   43600.00
--------------------------------------------
DEDUCTIONS
  Provident Fund    : Rs.    3600.00
  Professional Tax  : Rs.     200.00
--------------------------------------------
NET PAYABLE SALARY  : Rs.   39800.00
--------------------------------------------
```

## Test Cases

| Test Case | Input Provided | Expected Behavior | Actual Output Recorded |
| :--- | :--- | :--- | :--- |
| **1. Typical Input** | Name: `Ananya Verma`<br>Basic: `25000` | HRA = 10,000, TA = 1,600<br>Gross = 36,600 (> 15k, so PT = 200)<br>PF = 3,000, Net = 33,400 | Prints formatted payslip showing Net Payable Salary: `Rs. 33400.00`. |
| **2. Boundary Input** *(Gross ≤ ₹15,000)* | Name: `Karan Patel`<br>Basic: `9500` | HRA = 3,800, TA = 1,600<br>Gross = 14,900 (≤ 15k, so PT = 0)<br>PF = 1,140, Net = 13,760 | Prints formatted payslip with `Professional Tax : Rs. 0.00` and Net Salary: `Rs. 13760.00`. |
| **3. Boundary Input** *(Gross > ₹15,000 edge)* | Name: `Sneha Nair`<br>Basic: `9600` | HRA = 3,840, TA = 1,600<br>Gross = 15,040 (> 15k, so PT = 200)<br>PF = 1,152, Net = 13,688 | Prints formatted payslip with `Professional Tax : Rs. 200.00` and Net Salary: `Rs. 13688.00`. |
| **4. Invalid Input** *(Negative Salary)* | Name: `Vikram Rao`<br>Basic: `-5000` | Rejects negative amount and exits gracefully without crashing. | `Error: Basic salary must be greater than zero.` |
| **5. Invalid Input** *(Non-numeric text)* | Name: `Meera Joshi`<br>Basic: `twenty thousand` | Catches `ValueError` and prompts user to enter a valid number. | `Error: Invalid input. Please enter a numeric value for salary.` |

## Analytical Questions

**Q1. Explain how the modular design helps when the HRA rule changes next year.**  
Because all allowance calculations are isolated inside `allowances.py`, updating the HRA percentage only requires editing a single line in `get_hra()` (for example, changing `0.40` to `0.45`). The HR team member responsible for allowances can make and test this change without touching `deductions.py`, `payslip.py`, or `main.py`. This minimizes the risk of accidentally breaking tax rules or payslip formatting when updating company policies.

**Q2. Discuss circular import problems and how your design avoids them.**  
A circular import happens when two or more modules depend on each other directly or indirectly (for example, if `main.py` imports `deductions.py`, and `deductions.py` also tries to import `main.py`). When Python loads these files, one module tries to access functions from the other before it has finished initializing, resulting in an `ImportError` or `AttributeError`.  
My design avoids this by using a strict top-down hierarchy: `main.py` sits at the top and imports `allowances`, `deductions`, and `payslip`, while those three worker modules do not import `main.py` or each other. Instead of having `deductions.py` import `allowances.py` to find the gross salary, `main.py` computes the gross salary first and passes it into `deductions.calculate_total_deductions()` as an argument.

**Q3. What are the main limitations of your solution, and how would you improve it for real-world use?**  
* **No Data Persistence:** Currently, the program processes one employee at a time in memory and loses the data once the terminal closes. For a 40-employee firm, I would update `main.py` to read employee records from a CSV file or SQLite database and export all generated payslips into individual PDF files or a summary spreadsheet.
* **Hardcoded Rules and Tax Slabs:** Tax percentages and fixed allowances are hardcoded inside the functions. In a real-world system, these values should be stored in a separate configuration file (like `config.json`) so administrators can update rates without modifying Python source code.
* **Limited Deduction/Tax Logic:** Real payroll requires handling income tax (TDS), unpaid leave deductions, bonuses, and employee IDs to avoid issues when two employees share the same name.
