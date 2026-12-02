
from abc import ABC, abstractmethod


# ABSTRACTION: Abstract base class defining a blueprint for all employees
class Employee(ABC):
    def __init__(self, emp_id: int, name: str, base_salary: float):
        self.emp_id = emp_id
        self.name = name
        # ENCAPSULATION: Private attribute (__base_salary) protected from direct invalid changes
        self.__base_salary = 0.0
        self.set_salary(base_salary)

    def get_salary(self) -> float:
        return self.__base_salary

    def set_salary(self, amount: float):
        # EXCEPTION HANDLING & VALIDATION
        if amount < 0:
            raise ValueError("Salary cannot be negative.")
        self.__base_salary = amount

    @abstractmethod
    def calculate_pay(self) -> float:
        pass

    def get_details(self) -> str:
        return f"ID: {self.emp_id} | Name: {self.name} | Total Pay: ₹{self.calculate_pay():.2f}"


# INHERITANCE & POLYMORPHISM: FullTimeEmployee inherits from Employee
class FullTimeEmployee(Employee):
    def __init__(self, emp_id: int, name: str, base_salary: float, bonus: float):
        super().__init__(emp_id, name, base_salary)
        self.bonus = bonus

    def calculate_pay(self) -> float:
        return self.get_salary() + self.bonus


# INHERITANCE & POLYMORPHISM: Intern inherits from Employee with different pay logic
class Intern(Employee):
    def __init__(self, emp_id: int, name: str, stipend: float, months: int):
        super().__init__(emp_id, name, stipend)
        self.months = months

    def calculate_pay(self) -> float:
        return self.get_salary() * self.months


class PayrollManager:
    def __init__(self):
        # DATA STRUCTURES: Dictionary storing employee objects by ID
        self.employees = {}

    def add_employee(self, emp: Employee):
        if emp.emp_id in self.employees:
            raise KeyError(f"Employee ID {emp.emp_id} already exists.")
        self.employees[emp.emp_id] = emp

    def get_total_payroll(self) -> float:
        # LOOPS: Summing pay across all employees
        total = 0.0
        for emp in self.employees.values():
            total += emp.calculate_pay()
        return total


if __name__ == "__main__":
    manager = PayrollManager()
    try:
        emp1 = FullTimeEmployee(101, "Aarav Sharma", 30000, 5000)
        emp2 = Intern(102, "Priya Patil", 10000, 6)

        manager.add_employee(emp1)
        manager.add_employee(emp2)

        for emp in manager.employees.values():
            print(emp.get_details())

        print(f"Total Company Payout: ₹{manager.get_total_payroll():.2f}")

    except (ValueError, KeyError) as error:
        print(f"Error: {error}")
