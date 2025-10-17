from SistemaAmbientalIoT import SistemaAmbientalIoT
from abc import abstractmethod

class Sensor(SistemaAmbientalIoT):
    """
    Una ves hecho lo anterior se crea una Clase abstracta que define la estructura que deben seguir los sensores,
    Esta a su vez es una Clase hija de SistemaAmbientalIoT y una clase PADRE para los sensores
    """
    _contador_sensores = 0

    def __init__(self, sensor_id, ubicacion):
        # Esta parte se encarga de llamar al constructor de la clase padre (SistemaAmbientalIoT)
        super().__init__(sensor_id, ubicacion)
        Sensor._contador_sensores += 1

    @abstractmethod
    def leer(self):
        """ este metodo se utiliza para obtener la lectura del sensor"""
        pass
    
    def obtener_estado(self):
        """ Despues se debe implementar el metodo de la clase padre"""
        # aqui el sensor muestra la lectura del modulo como su estado
        return self.leer()

    def calibrar(self):
        """ Usamos este mettodo para la calibracion de todos los sensores"""
        print(f"Calibrando sensor '{self._dispositivo_id}'")

    @classmethod
    def obtener_total_sensores(cls):
        """Este metodo de clase devuelve el numero total de sensores creados"""
        return cls._contador_sensores