class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def __str__(self):
        return f"Employee Name: {self.name}, Salary: {self.salary}"


class Manager(Employee):
    def __init__(self, name, salary, department_name):
        super().__init__(name, salary)
        self.department_name = department_name

    def __str__(self):
        return (f"Manager Name: {self.name}, Salary: {self.salary}, "
                f"Department: {self.department_name}")


class Developer(Employee):
    def __init__(self, name, salary, programming_language):
        super().__init__(name, salary)
        self.programming_language = programming_language

    def __str__(self):
        return (f"Developer Name: {self.name}, Salary: {self.salary}, "
                f"Language: {self.programming_language}")


manager1 = Manager("Alice", "50000", "IT")
developer1 = Developer("Bob", "45000", "Python")

print(manager1)
print(developer1)
