"""
Main entry point for the PAYMOD application.
Coordinates user inputs, salary calculations, and payslip generation.
"""

import allowances
import deductions
import payslip

def process_payroll():
    print("=== PAYMOD Payroll System ===")
    emp_name = input("Enter Employee Name: ").strip()
    
    if not emp_name:
        print("Error: Employee name cannot be blank.")
        return

    try:
        basic_pay = float(input("Enter Basic Salary (Rs.): "))
    except ValueError:
        print("Error: Invalid input. Please enter a numeric value for salary.")
        return

    if basic_pay <= 0:
        print("Error: Basic salary must be greater than zero.")
        return

    # Step 1: Calculate earnings
    hra, ta, total_allowances = allowances.calculate_total_allowances(basic_pay)
    gross_salary = basic_pay + total_allowances

    # Step 2: Calculate deductions
    pf, pt, total_deductions = deductions.calculate_total_deductions(basic_pay, gross_salary)

    # Step 3: Compute net salary and display payslip
    net_salary = gross_salary - total_deductions
    payslip.print_payslip(emp_name, basic_pay, hra, ta, gross_salary, pf, pt, net_salary)

if __name__ == "__main__":
    process_payroll()
