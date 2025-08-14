class Car:
    def wheels(self):
        print("wheels")
    def Adas_fun(self):
        print("Car is coming with Adas function")
    def engine(self):
        print("Car is super power")
    def milage(self):
        print("Efficient car")
class Dzire(Car):
    def budget(self):
        print("Dzire known for middle car")
class Nexon(Car):
    def build_quality(self):
        print("Tata has 5 star Global Ncap rating")
print("----------TATA NEXON-----------")
tata=Nexon()
tata.Adas_fun()
tata.build_quality()
print("----------Maruti suzuki---------")
maruti=Dzire()
maruti.milage()
maruti.engine()