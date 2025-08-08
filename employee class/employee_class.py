



class person:
    def __init__(self,name,age,gender):
        self.name=name
        self.age=age
        self.gender=gender
        
    def p_details(self):
        print("The name of employee is :  ",self.name)
        print("The age of employee is :  ",self.age)
        print("The gender of employee is :  ",self.gender)
    
class employee(person):
    def __init__(self, name, age, gender,department,id, salary):
        super().__init__(name, age, gender)
        self.department=department
        self.salary=salary
        self.id=id
        
    def show_details(self):
        print("Department of employee is:  ", self.department)
        print("The ID of employee is:  ", self.id)
        print("The salary of employee is:  ", self.salary)



results=employee("Atif",23,"male","information",30000,2445)   # Enter name age gender employee and salary
results.p_details()
results.show_details()