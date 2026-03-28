class Hisob:
    def __init__(self, balans=0):
        self.balans = balans

    def qosh(self, summa):
        self.balans += summa

    def yech(self, summa):
        if self.balans >= summa:
            self.balans -= summa

h = Hisob(100)
h.qosh(50)
h.yech(30)
print(h.balans)

class Hisob:
    def __init__(self, balans=0):
        self.balans = balans

    def qosh(self, summa):
        self.balans += summa

    def yech(self, summa):
        if self.balans >= summa:
            self.balans -= summa

h = Hisob(100)
h.qosh(50)
h.yech(30)
print(h.balans)

