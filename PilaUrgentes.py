class PilaUrgentes:
    def __init__(self):
        self.pila = []

    def agregar(self, cliente):
        if cliente.prioridad.lower() == "urgente":
            self.pila.append(cliente)

    def eliminar(self, nombre):
        for c in self.pila:
            if c.nombre.lower() == nombre.lower():
                self.pila.remove(c)
                return

    def mostrar(self):
        print("\n=== PILA URGENTES ===")
        if not self.pila:
            print("No hay urgentes")
            return

        for c in reversed(self.pila):
            print(c)