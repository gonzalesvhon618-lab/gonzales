class Person_vldg:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def display_info_vldg(self):
        print("Name:", self.name)
        print("Age:", self.age)

p1_vldg = Person_vldg("Juan", 20)
p1_vldg.display_info_vldg()
