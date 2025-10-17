from SistemaAmbientalIoT import SistemaAmbientalIoT
from abc import abstractmethod

class Actuador(SistemaAmbientalIoT):
    """
    A continuacion esta clase define la estructura para los actuadores.
    esta tambien es una clase hija de SistemaAmbientalIoT y una clase PADRE para los actuadores
    """
    def __init__(self, actuador_id, ubicacion):
        # Llama al constructor de su clase padre (SistemaAmbientalIoT)
        super().__init__(actuador_id, ubicacion)
        self._activo = False # Estado base para todos los actuadores (inactivos)

    @abstractmethod
    def activar(self):
        """ Ahora definimos eñ metodo que activa el actuador y devuelve el analizis de estado del mismo"""
        pass

    def obtener_estado(self):
        """ Aqui nueevamente se implementa el metodo abstracto de la clase padre"""
        # aqui los actuadores reportan sus accioness como el estado actual
        return self.activar()