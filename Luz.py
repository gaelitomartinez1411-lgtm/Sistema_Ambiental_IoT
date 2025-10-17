from Actuador import Actuador

class Luz(Actuador):
    """ Creamos un actuador de tipo Luz, el cual hereda los metodos de la clase actuador"""
    def activar(self):
        """Este metodo ahora alterna (enciende/apaga) el estado de la luz."""
        self._activo = not self._activo
        estado_texto = "ON" if self._activo else "OFF"
        mensaje = f"Luz '{self._dispositivo_id}' {estado_texto}"
        return mensaje