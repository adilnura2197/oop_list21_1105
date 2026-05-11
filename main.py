class Telefon:
    def __init__(self, model):
        self.model = model


class Dokon:
    def __init__(self):
        self.telefonlar = []

    def add_phone(self, phone):
        self.telefonlar.append(phone.model)

    def show(self):
        print(self.telefonlar)


t1 = Telefon("Redmi")
t2 = Telefon("iPhone")

d1 = Dokon()
d1.add_phone(t1)
d1.add_phone(t2)
d1.show()
