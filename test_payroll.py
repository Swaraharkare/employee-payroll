
import pytest
from payroll import FullTimeEmployee, Intern, PayrollManager


def test_full_time_pay():
    emp = FullTimeEmployee(1, "Rohan", 25000, 5000)
    assert emp.calculate_pay() == 30000


def test_intern_pay():
    intern = Intern(2, "Sneha", 8000, 6)
    assert intern.calculate_pay() == 48000


def test_negative_salary_raises_error():
    with pytest.raises(ValueError):
        FullTimeEmployee(3, "Test", -5000, 1000)


def test_duplicate_employee_id():
    manager = PayrollManager()
    emp1 = Intern(10, "Amit", 5000, 3)
    emp2 = Intern(10, "Duplicate", 6000, 3)
    manager.add_employee(emp1)
    with pytest.raises(KeyError):
        manager.add_employee(emp2)
