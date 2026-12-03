"""
Module for calculating employee allowances based on basic pay.
Handled by the HR/Compensation team.
"""

def get_hra(basic_pay):
    # HRA is 40% of the basic salary
    return basic_pay * 0.40

def get_travel_allowance():
    # Fixed monthly travel allowance
    return 1600.0

def calculate_total_allowances(basic_pay):
    hra = get_hra(basic_pay)
    ta = get_travel_allowance()
    return hra, ta, (hra + ta)
