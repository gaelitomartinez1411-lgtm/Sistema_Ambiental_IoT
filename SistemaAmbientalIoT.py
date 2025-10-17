from abc import ABC , abstractmethod
import SistemaAmbientalIoT as SistemaAmbientalIoT
class SistemaAmbientalIoT(ABC):
    """
    aqui tuvimos que definir la clase abstracta base para CUALQUIER dispositivo
    por lo que esta es la clase de mas alto nivel dentro del codigo
    """
    def __init__(self, dispositivo_id, ubicacion):
        self._dispositivo_id = dispositivo_id
        self._ubicacion = ubicacion
        print(f"Dispositivo '{self._dispositivo_id}' inicializado en {self._ubicacion}")

    @abstractmethod
    def obtener_estado(self):
        """ en esta parte establecemos un metodo abstracto que todas las clases hijas deben implementar"""
        pass