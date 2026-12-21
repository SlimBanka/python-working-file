class Car:

    def __init__(self, model, year, km=0):
        self.km = km
        self.model = model
        self.year = year
        self.engin_posishion = False

    def start_engine(self):
        if self.engin_posishion == False:
            self.engin_posishion = True
            print('Двигатель запущен')
        else:
            print('Двигатель уже запущен')

    def stop_engine(self):
        if self.engin_posishion == True:
            self.engin_posishion = False
            print('Двигатель остановлен')
        else:
            print('Двигатель уже остановлен')

    def drive(self, drive):
        if self.engin_posishion == True:
            self.km += drive
            print(f'Проехали {drive}, Ваш текущий пробег {self.km}')
        else:
            print('Сначало запустите двигатель')

    def info(self):
        print(f'Ваш автомобиль {self.model}, {self.year} года выпуска, текущий пробег {self.km}.')

my_car = Car('Ford', 2012, 100)
my_car.info()
my_car.start_engine()
my_car.drive(60)
my_car.info()