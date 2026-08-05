from employee import *

def main():
    print("Company: ", Employee.company_name)
    print("Employees before: ",Employee.total_employees)
    try:
        e1 = Employee("101","Ravi Kumar", "Engineering",60000.00,123)
        e2= Employee("102", "Anita Sharma", "Finance",75000.00,345)
        print(e1)
        print(e2)
    except ValueError as e:
        print("ERROR: ",e)
    print("Employees after: ",Employee.get_total_employees())
    print("PF for e1:",e1.calculate_pf())
    print("After 10% hike:",e1.apply_hike(10))
    print(e1.transfer_department("Data Science"))
    print("is_valid_salary(9000): ", Employee.is_valid_salary(9000))

    try:
        e1.salary = 5000
    except ValueError as e:
        print("Blocked: ", e)
    

    try:
        e1.emp_id ="999"
    except AttributeError as e:
        print("Blocked: ",e)
    
    print("proteced: ",e1._department)
    print("private: ",e1._Employee__pan_number)
if __name__ =="__main__":
    main()