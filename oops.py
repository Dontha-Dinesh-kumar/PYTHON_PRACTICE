from abc import ABC, abstractmethod
class Cal(ABC):
    @abstractmethod
    def area(self):
        pass
class rectangle(Cal):
    
    def area(self,l,b=2):

        return (l*b)
    
    def area(self,l,b):
        return (l*b)
    
class Square(Cal):
    def __init__(self,s):
        self.__s=s
    def get_formula(self):
        return (f"{self.__s} * {self.__s} = {self.__s*self.__s}")
    def area(self):
        return (self.__s*self.__s)
s=Square(5)
print(s.get_formula())
print(s.area())
r=rectangle()
print(r.area(5,10))