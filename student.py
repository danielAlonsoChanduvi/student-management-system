class Student:

    """
    Initialize a Student object with personal information.
    """
    def __init__(self, dni, lastname, firstname, name=None, age=None):
        """
        Initialize a new Student.
        
        Args:
            dni (str): National ID number
            lastname (str): Student's last name
            firstname (str): Student's first name
            name (str, optional): Student's full name. Defaults to None.
            age (int, optional): Student's age. Defaults to None.
        """
        self.dni = dni
        self.lastname = lastname
        self.name = name
        self.age = age

    def update_info(self, name=None, lastname=None, age=None):
        if name:
            self.name = name
        if lastname:
            self.lastname = lastname
        if age:
            self.age = age

    def __str__(self):
        """String representation of Student."""
        info = f"DNI: {self.dni}, Lastname: {self.lastname}"

        if self.name:
            info += f", Name: {self.name}"
        if self.age:
            info += f", Age: {self.age}"
        
        return info
    
    def __repr__(self):
        return f"Student(dni='{self.dni}', name='{self.name}', lastname='{self.lastname}', age='{self.age}')"