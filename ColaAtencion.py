from collections import deque

class ColaAtencion:
    def __init__(self):
        self.colas = {
            "limpieza": deque(),
            "calzas": deque(),
            "extracción": deque(),
            "diagnóstico": deque()
        }
        self.servicios = list(self.colas.keys())
        self.turno = 0

    def agregar(self, cliente):
        servicio = cliente.tipo_cita.lower()
        if servicio in self.colas:
            self.colas[servicio].append(cliente)

    def atender_round_robin(self):
        n = len(self.servicios)

        for _ in range(n):
            servicio = self.servicios[self.turno]
            cola = self.colas[servicio]

            self.turno = (self.turno + 1) % n

            if cola:
                return cola.popleft()

        return None

    def eliminar(self, nombre):
        for cola in self.colas.values():
            for c in list(cola):
                if c.nombre.lower() == nombre.lower():
                    cola.remove(c)
                    return True
        return False

    def mostrar(self):
        print("\n=== COLAS POR SERVICIO ===")
        for servicio, cola in self.colas.items():
            print(f"\n{servicio.upper()}:")
            if not cola:
                print("  (vacía)")
            else:
                for c in cola:
                    print(" ", c)