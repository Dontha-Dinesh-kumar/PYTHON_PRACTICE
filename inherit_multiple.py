class TV:
    def tv(self):
        print("Smart TV's with internet access & gaming")
class Washing_Machine:
    def wm(self):
        print("Smart washing machine with time mgmt")
class AC:
    def ac(self):
        print("Smart AC's temp control")
class Electronic(TV,Washing_Machine,AC):
    def ele(self):
        print("--All are made of Electronics---")
ob=Electronic()
ob.ele()
ob.tv()
ob.wm()
ob.ac()