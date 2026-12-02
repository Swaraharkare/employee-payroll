# Employee Payroll & Role Management System

A modular command-line payroll application built in Python demonstrating all four pillars of Object-Oriented Programming (OOP), structured exception handling, and automated unit testing with Pytest.

## Key Features & OOP Concepts
* **Abstraction:** Uses Python's `abc` module (`Employee` abstract base class) to define a standard payout blueprint.
* **Encapsulation:** Protects salary attributes (`__base_salary`) using getter and setter methods with validation.
* **Inheritance & Polymorphism:** Implements `FullTimeEmployee` and `Intern` subclasses overriding `calculate_pay()` with role-specific calculation logic.
* **Exception Handling:** Raises `ValueError` for invalid/negative salaries and `KeyError` for duplicate employee IDs.
* **Unit Testing:** Includes automated `pytest` test cases covering payout logic and error scenarios.

## Tech Stack
* **Language:** Python 3.x
* **Testing:** Pytest
* **Tools:** PyCharm

## How to Run & Test
1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd employee-payroll-oop
   ```
2. **Install Pytest:**
   ```bash
   pip install pytest
   ```
3. **Run the program:**
   ```bash
   python payroll.py
   ```
4. **Run unit tests:**
   ```bash
   pytest -v
   ```
