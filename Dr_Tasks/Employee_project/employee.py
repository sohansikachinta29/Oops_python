class Employee:
    company_name="TechCorp Solutions"
    total_employees = 0
    pf_percentage = 12.0
    MIN_SALARY = 15000
    MAX_SALARY = 500000

    def __init__(self, emp_id,name, department, salary , pan_number):
        self._emp_id = emp_id
        self.name = name
        self._department = department
        self.salary = salary
        self.__pan_number = pan_number
        Employee.total_employees += 1
    @property
    def emp_id(self):
        return self._emp_id
    
    @property
    def salary(self):
        return self._salary
    @salary.setter
    def salary(self,value):
        if(value < Employee.MIN_SALARY or value > Employee.MAX_SALARY):
            raise ValueError(f"Salary must be between {Employee.MIN_SALARY} and {Employee.MAX_SALARY}, got {value}")
        self._salary = value
    
        
    def apply_hike(self,percent):
        if(percent>=0 and percent <=50):
            new_salary=self._salary+self._salary*(percent/100)
            self._salary = new_salary
            return self._salary
        else:
            raise ValueError("Percent should between 0-50")

    def calculate_pf(self):
        return self._salary * (Employee.pf_percentage/100)
    
    def transfer_department(self, new_dept):
        old=self._department
        self._department = new_dept
        return (f"{self.name} moved from {old} to {self._department}")

    @classmethod
    def get_total_employees(cls):
        return cls.total_employees
    
    @staticmethod
    def is_valid_salary(amount):
        return Employee.MIN_SALARY <= amount <=Employee.MAX_SALARY
    
    def __str__(self):
        return (f"Employee[{self._emp_id}] {self.name} | {self._department} | {self._salary}")


    