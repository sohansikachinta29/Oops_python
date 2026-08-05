class Student:
    college_name = "Aditya Institute of Technology"
    total_students = 0
    PASS_MARK = 35
    MAX_SUBJECTS = 5

    def __init__(self, name, roll_number, branch, **marks):
        self.name = name
        self._roll_number = roll_number
        self._branch = branch
        self.__marks = marks
        Student.total_students+=1
    
    @property
    def roll_number(self):
        return self._roll_number
    
    @property
    def average(self):
        if(self.__marks):
            return sum(self.__marks.values())/len(self.__marks)
        return 0.0
    
    @property
    def grade(self):
        if(self.average>=90):
            return 'A+'
        elif (self.average>=75 and self.average<=89.99):
            return 'A'
        elif(self.average>=60 and self.average<=74.99):
            return 'B'
        elif(self.average>=35 and self.average<=59.99):
            return 'C'
        else:
            return 'F'

    def __str__(self):
        return (f"Student[{self._roll_number}]  {self.name} | {self._branch} | Avg:{self.average:.2f} | Grade:{self.grade}")

    def add_marks(self, subject, mark):
        if not isinstance(mark, (int,float)):
            raise TypeError("marks should be integers")
        if mark<0 or mark>100:
            raise ValueError(f"Blocked(mark {mark}): Mark should between 0 and 100,got {mark}")
        if len(self.__marks)>Student.MAX_SUBJECTS and subject not in self.__marks:
            raise ValueError("length of the subjects should be less than or equal to maximum subjects")
        self.__marks[subject]=mark

    def get_marks(self):
        return self.__marks

    def has_passed(self):
        for i in self.__marks.values():
            if(i < 35):
                return False
        return True
    
    def change_branch(self, new_branch):
        old = self._branch
        self._branch = new_branch
        return (f"{self.name} moved from {old} to {self._branch}")

    @classmethod
    def get_total_students(cls):
        return Student.total_students
    
    @staticmethod
    def is_valid_mark(mark):
        if(mark>0 and mark<100):
            return f"is_valid_mark({mark}): True"
        return f"is_valid_mark({mark}): False"


            
    




        

    

    
    