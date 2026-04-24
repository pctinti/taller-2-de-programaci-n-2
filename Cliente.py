from datetime import date

class Cliente:
    def __init__(self, nombre, tipo_cita, prioridad, fecha):

        if not nombre.isalpha():
            raise ValueError("Nombre inválido")

        if tipo_cita.lower() not in ["extracción", "limpieza", "calzas", "diagnóstico"]:
            raise ValueError("Tipo inválido")

        if prioridad.lower() not in ["urgente", "normal"]:
            raise ValueError("Prioridad inválida")

        if not isinstance(fecha, date):
            raise ValueError("Fecha inválida")

        self.nombre = nombre
        self.tipo_cita = tipo_cita
        self.prioridad = prioridad
        self.fecha = fecha

    def __str__(self):
        return f"{self.nombre} | {self.tipo_cita} | {self.prioridad} | {self.fecha}"