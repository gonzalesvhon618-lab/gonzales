class Car_vldg:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year
    
    def display_car_vldg(self):
        print(self.brand, self.model, self.year)

car1_vldg = Car_vldg("Toyota", "Corolla", 2020)
car1_vldg.display_car_vldg()
