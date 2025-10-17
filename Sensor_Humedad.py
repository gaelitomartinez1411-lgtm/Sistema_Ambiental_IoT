from Sensor import Sensor
import random

class SensorHumedad(Sensor):
    """Sensor de Humedad. la cual hereda los metodos de la clase padre Sensor"""
    def leer(self):
        lectura = random.uniform(40.0, 75.0)
        return {"id": self._dispositivo_id, "tipo": "Humedad", "valor": lectura, "unidad": "%HR"}
