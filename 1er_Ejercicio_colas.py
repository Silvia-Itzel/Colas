class Cola:
    def __init__(self):
        self.items = []

    def encolar(self, x):
        self.items.append(x)

    def desencolar(self):
        return self.items.pop(0)

    def vacia(self):
        return len(self.items) == 0


def sumar_colas(c1, c2):
    resultado = Cola()
    while not c1.vacia() and not c2.vacia():
        resultado.encolar(c1.desencolar() + c2.desencolar())
    return resultado


a = Cola(); b = Cola()
for x in [3,4,2,8,12]: a.encolar(x)
for x in [6,2,9,11,3]: b.encolar(x)

r = sumar_colas(a, b)
print("Cola resultado:", r.items)
