"""
Module for calculating statutory deductions like PF and Professional Tax.
Handled by the Finance/Compliance team.
"""

def get_pf(basic_pay):
    # Provident Fund is 12% of basic salary
    return basic_pay * 0.12

def get_professional_tax(gross_salary):
    # Professional tax applies only if gross salary exceeds 15,000
    if gross_salary > 15000:
        return 200.0
    return 0.0

def calculate_total_deductions(basic_pay, gross_salary):
    pf = get_pf(basic_pay)
    pt = get_professional_tax(gross_salary)
    return pf, pt, (pf + pt)
