
class Employee:
    """Сотрудник компании."""

    def __init__(self, employee_id, name, base_salary):
        self.id = employee_id
        self.name = name
        self.base_salary = base_salary

    def calculate_salary(self):
        """Рассчитывает зарплату сотрудника."""
        return self.base_salary


class Manager(Employee):
    """Менеджер с премией."""

    def __init__(self, employee_id, name, base_salary, bonus):
        super().__init__(employee_id, name, base_salary)
        self.bonus = bonus

    def calculate_salary(self):
        """Рассчитывает зарплату сотрудника."""
        return self.base_salary + self.bonus


class Developer(Employee):
    """Разработчик с доплатой за проекты."""

    def __init__(self, employee_id, name, base_salary, projects_done):
        super().__init__(employee_id, name, base_salary)
        self.projects_done = projects_done

    def calculate_salary(self):
        """Рассчитывает зарплату сотрудника."""
        return self.base_salary + self.projects_done * 10000


if __name__ == "__main__":
    emp_max = Employee(1, "Max", 50000)
    man_nir = Manager(2, "Nir", 50000, 10000)
    dev_lin = Developer(3, "lin", 50000, 5)
    print(emp_max.calculate_salary())
    print(man_nir.calculate_salary())
    print(dev_lin.calculate_salary())
