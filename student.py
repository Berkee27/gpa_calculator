class Student:
    def __init(self, first_name: str, last_name: str):
        self.first_name = first_name
        self.last_name = last_name
        self.grades =[]

    def add_grade(self, grade: float):
        if 0<= grade <=100:
            self.grades.append(grade)
        else:
            print('Grade out of range')

    def calculate_gpa(self):
        if not self.grades:
            return 0.0
        return sum(self.grades) / len(self.grades)

    def get_status(self):
        gpa = self.calculate_gpa()
        if gpa > 60:
            return "you pass"
        return "you fail"
    def __str__(self):
        gpa = self.calculate_gpa()
        return f"{self.first_name} {self.last_name} - Average: {gpa:.2f} ({self.get_status()})"



