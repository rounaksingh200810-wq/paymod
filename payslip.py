"""
Module responsible for formatting and displaying the final salary slip.
Handled by the Reporting team.
"""

def print_payslip(emp_name, basic, hra, ta, gross, pf, pt, net_salary):
    line = "-" * 44
    print("\n" + line)
    print("             MONTHLY PAYSLIP")
    print(line)
    print(f"Employee Name       : {emp_name}")
    print(line)
    print("EARNINGS")
    print(f"  Basic Salary      : Rs. {basic:>10.2f}")
    print(f"  HRA (40%)         : Rs. {hra:>10.2f}")
    print(f"  Travel Allowance  : Rs. {ta:>10.2f}")
    print(line)
    print(f"Gross Salary        : Rs. {gross:>10.2f}")
    print(line)
    print("DEDUCTIONS")
    print(f"  Provident Fund    : Rs. {pf:>10.2f}")
    print(f"  Professional Tax  : Rs. {pt:>10.2f}")
    print(line)
    print(f"NET PAYABLE SALARY  : Rs. {net_salary:>10.2f}")
    print(line + "\n")
