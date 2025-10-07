class Cola:
    def __init__(self):
        self.items = []
    def encolar(self, x): self.items.append(x)
    def desencolar(self): return self.items.pop(0) if self.items else None

colas = {}

def llegada(servicio, num):
    if servicio not in colas: colas[servicio] = Cola()
    colas[servicio].encolar(num)
    print(f"Llegó cliente {num} a {servicio}")

def atender(servicio):
    if servicio in colas:
        c = colas[servicio].desencolar()
        print(f"Atendiendo cliente {c} de {servicio}" if c else "Cola vacía")
    else:
        print("No existe ese servicio")

# Ejemplo
llegada("Auto", 1)
llegada("Auto", 2)
llegada("Vida", 1)
atender("Auto")
atender("Vida")
