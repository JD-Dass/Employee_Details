from abc import ABC, abstractmethod

class employee_personal_details:
    def __init__(
            self,
            id = 000000, 
            name = "Employee", 
            age = 00, 
            gender = "Not Specified", 
            mobileno = 0000000000, 
            email = "employee0000@gmail.com", 
            ):
        
        self.id = id
        self.name = name
        self.age = age
        self.gender = gender
        self._mobileno = mobileno
        self._email = email    
    
class employee_official_details(ABC):
    def __init__(
            self,
            personal_details,
            basic_salary = 000000,
            joining_date = "00-00-0000", 
            employee_type = "Not Specified", 
            shift_timing = "Not Specified", 
            status = "Not Specified"
            ):
        
        self.personal_details = personal_details
        self._basic_salary = basic_salary
        self.__joining_date = joining_date
        self.__employee_type = employee_type
        self.__shift_timing = shift_timing
        self.__status = status

    @abstractmethod
    def get_role(self):
        pass

    @abstractmethod
    def calculate_salary(self):
        pass

    def employee_details(self):

        print("_______Employee Complete DEtails_______")
        print(f"\nEmployee ID          :    {self.personal_details.id}")
        print(f"\nEmployee NAME        :    {self.personal_details.name}")
        print(f"\nEmployee AGE         :    {self.personal_details.age}")
        print(f"\nEmployee GENDER      :    {self.personal_details.gender}")
        print(f"\nEmployee CONTACT     :    {self.personal_details._mobileno}")
        print(f"\nEmployee EMAIL       :    {self.personal_details._email}")
        print(f"\nEmployee DEPARTMENT  :    {self.get_role()}")
        print(f"\nEmployee SALARY      :    {self.calculate_salary()}")
        print(f"\nEmployee JOINING DATE:    {self.__joining_date}")
        print(f"\nEmployee TYPE        :    {self.__employee_type}")
        print(f"\nEmployee SHIFT TIMING:    {self.__shift_timing}")
        print(f"\nEmployee STATUS      :    {self.__status}")


class front_end_developer(employee_official_details):

    def get_role(self):
        return "Front End Developer"
    
    def calculate_salary(self):
        salary = self._basic_salary * 0.10
        return self._basic_salary + salary
    
    
class back_end_developer(employee_official_details):
    
    def get_role(self):
        return "Back End Developer"
    
    def calculate_salary(self):
        salary = self._basic_salary * 0.20
        return self._basic_salary + salary
    
    
class manager(employee_official_details):
    
    def get_role(self):
        return "Manager"
    
    def calculate_salary(self):
        salary = self._basic_salary * 0.40
        return self._basic_salary + salary
    
epd1 = employee_personal_details(
    id = 101, 
    name = "Dass", 
    age = 21, 
    gender = "Male", 
    mobileno = 2287327392, 
    email = "employee0000@gmail.com",
)

epd2 = employee_personal_details(
    id = 201,
    name = "Ravi", 
    age = 25,
    gender = "Male",
    mobileno = 2287327393,
    email = "employee0001@gmail.com",
)

epd3 = employee_personal_details(
    id = 1001,
    name = "Suwathi", 
    age = 21,
    gender = "Female",
    mobileno = 2287427393,
    email = "employee0001@gmail.com",
)

Front_End = front_end_developer(
    epd1,
    basic_salary = 40000,
    joining_date = "01-01-2001", 
    employee_type = "Full Time", 
    shift_timing = "9AM-5PM", 
    status = "Avtive"
)

Back_End = back_end_developer(
    epd2,
    basic_salary = 50000,
    joining_date = "01-01-2001", 
    employee_type = "Full Time", 
    shift_timing = "9AM-5PM", 
    status = "Avtive"
)
    
Manager = manager(
    epd3,
    basic_salary = 40000,
    joining_date = "01-01-2001", 
    employee_type = "Full Time", 
    shift_timing = "9AM-5PM", 
    status = "Avtive"
)

Front_End.employee_details()
Back_End.employee_details()
Manager.employee_details()