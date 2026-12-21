class Bilding:
    year = None
    city = None

    def __init__(self, year, city):
        self.year = year
        self.city = city

    def get_info(self):
        print('Year:', self.year, 'city:', self.city)

class School(Bilding):
    puiple = 0

    def __init__(self, puiple, year, city):
        super(School, self).__init__(year, city)
        self.puiple = puiple

    def get_info(self):
        super(School, self).get_info()
        print('Puiple:', self.puiple)

class House(Bilding):
    pass

class Shop(Bilding):
    pass

school_12 = School(120,2000, 'Kazan')
school_12.get_info()