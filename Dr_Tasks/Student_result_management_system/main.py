from stuent import *

def main():
    print("College: ", Student.college_name)
    print("Total students: ", Student.total_students)
    s1 = Student('Ravi Kumar', 101, 'CSE', Maths=92, Physics=88,Chemistry=76)
    s2=Student('Anita Sharma', 102, 'ECE', Maths=34, Physics=40.5,Chemistry=37.5)

    print(s1)
    print(s2)
    print("s1 marks: ", s1.get_marks())
    print(f"s1 passed: {s1.has_passed()}")
    print(f"s2 passed: {s2.has_passed()}")
    print(f"{s1.change_branch('IT')}")
    print(Student.is_valid_mark(105))
    try:
        s1.add_marks('Maths',150)
    except ValueError as e:
        print(e)
    
    try:
        s1.average=90
    except AttributeError as e:
        print("Blocked(write average): ",e)

    try:
        s1.roll_number = 34
    except AttributeError as e:
        print("Blocked(write roll): ", e)
    
    print("protedcted: ", )
    print("private: ", s1._branch)
if __name__=="__main__":
    main()