from Actuador import Actuador

class Ventilador(Actuador):
    """Despues creamos otro actuador de tipo Ventilador,el cual hereda los metodos de la clase actuador"""
    def activar(self):
        """Este metodo ahora alterna (enciende/apaga) el estado del ventilador."""
        self._activo = not self._activo
        estado_texto = "encendido" if self._activo else "apagado"
        mensaje = f"Ventilador '{self._dispositivo_id}' {estado_texto}"
        return mensaje