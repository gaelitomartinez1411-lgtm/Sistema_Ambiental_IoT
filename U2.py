from abc import ABC, abstractmethod
import random

# Parte 1. se creo la Clase abuela o SUPERCLASE inicial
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

# Parte 2- Clases padre/ hijas de SistemaAmbientalIoT) -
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


# Parte 3- Aqui creamos las clases Hijas (o nietas de la super class SistemaAmbientalIoT
class SensorTemp(Sensor):
    """Sensor de Temperatura, la cual hereda los metodos de la clase padre Sensor"""
    def leer(self):
        lectura = random.uniform(18.0, 30.0)
        return {"id": self._dispositivo_id, "tipo": "Temperatura", "valor": lectura, "unidad": "°C"}

    @staticmethod
    def celsius_a_fahrenheit(celsius):
        """Aqui se agrega un metodo estatico para pasar de grados Celsius a Fahrenheit."""
        return (celsius * 9/5) + 32

class SensorHumedad(Sensor):
    """Sensor de Humedad. la cual hereda los metodos de la clase padre Sensor"""
    def leer(self):
        lectura = random.uniform(40.0, 75.0)
        return {"id": self._dispositivo_id, "tipo": "Humedad", "valor": lectura, "unidad": "%HR"}

class Luz(Actuador):
    """ Creamos un actuador de tipo Luz, el cual hereda los metodos de la clase actuador"""
    def activar(self):
        """Este metodo ahora alterna (enciende/apaga) el estado de la luz."""
        self._activo = not self._activo
        estado_texto = "ON" if self._activo else "OFF"
        mensaje = f"Luz '{self._dispositivo_id}' {estado_texto}"
        return mensaje

class Ventilador(Actuador):
    """Despues creamos otro actuador de tipo Ventilador,el cual hereda los metodos de la clase actuador"""
    def activar(self):
        """Este metodo ahora alterna (enciende/apaga) el estado del ventilador."""
        self._activo = not self._activo
        estado_texto = "encendido" if self._activo else "apagado"
        mensaje = f"Ventilador '{self._dispositivo_id}' {estado_texto}"
        return mensaje

# Parte 4 - Creacion del programa principal del codigo
if __name__ == "__main__":
    print("\n> Configurando sistema de monitoreo ambiental<\n ")
    

    dispositivos = [
        SensorTemp("TEMP_Sala", "Sala"),
        SensorHumedad("HUM_Cuarto", " Cuarto Principal"),
        SensorTemp("TEMP_Cocina", "Cocina"),
        Luz("Luz_Comedor", "Comedor"),
        Ventilador("Ventilador_Taller", "Taller")
    ]
    print("_" * 60)
    
    resultados_lecturas = []
    actuadores_activados = []


    #Aqui aplicamos polimorfismos con herencia para ver todos los dispositivos
    print("\n[>] Recopilando datos de los dispositivos\n ")
    for dispositivo in dispositivos:
        # Todos los objetos son 'SistemaAmbientalIoT' y tienen el método 'obtener_estado'
        estado = dispositivo.obtener_estado()
        
        # Guardamos el resultado en la lista correcta según su tipo
        if isinstance(dispositivo, Sensor):
            resultados_lecturas.append(estado)
            print(f"Lectura de Sensor '{estado['id']}': {estado['valor']:.2f} {estado['unidad']}")
        elif isinstance(dispositivo, Actuador):
            actuadores_activados.append(estado)
            print(f"Estado: {estado}")
            
            # Demostración para la luz: la activamos una segunda vez para apagarla
            if isinstance(dispositivo, Luz):
                print("... Apagando la luz ")
                estado_apagado = dispositivo.obtener_estado()
                actuadores_activados.append(estado_apagado)
                print(f"Estado: {estado_apagado}")

    print("_" * 60)
    
    
    print("\n--- Informe ---")
    
    total_sensores = Sensor.obtener_total_sensores()
    print(f"\n[] Número total de sensores creados: {total_sensores}")
    
    print("\n[>] Resultados de todas las lecturas:\n")
    for lectura in resultados_lecturas:
        if lectura['tipo'] == 'Temperatura':
            temp_c = lectura['valor']
            temp_f = SensorTemp.celsius_a_fahrenheit(temp_c)
            print(f"  - {lectura['id']} ({lectura['tipo']}): {temp_c:.2f}{lectura['unidad']} (~{temp_f:.2f}°F)")
        else:
            print(f"  - {lectura['id']} ({lectura['tipo']}): {lectura['valor']:.2f}{lectura['unidad']}")
            
    print("\n[>] Historial de activación de actuadores:\n")
    for estado in actuadores_activados:
        print(f"  - {estado}")
        
    print("_" * 60)
    print("Fin del monitoreo.")

