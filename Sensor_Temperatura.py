from Sensor import Sensor
import random

class SensorTemp(Sensor):
    """Sensor de Temperatura, la cual hereda los metodos de la clase padre Sensor"""
    def leer(self):
        lectura = random.uniform(18.0, 30.0)
        return {"id": self._dispositivo_id, "tipo": "Temperatura", "valor": lectura, "unidad": "°C"}

    @staticmethod
    def celsius_a_fahrenheit(celsius):
        """Aqui se agrega un metodo estatico para pasar de grados Celsius a Fahrenheit."""
        return (celsius * 9/5) + 32
