class SR:
    def __init__(self,name):
        self.name=name
        print("constr parent",self.name)
    def display(s):
        print("praeent")
class SRU(SR):
    def __init__(self):
        super().__init__()
        super().display()

    def display(s):
        print("child")
o=SRU()
