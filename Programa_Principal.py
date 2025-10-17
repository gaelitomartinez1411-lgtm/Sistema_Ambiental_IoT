from Sensor_Temperatura import SensorTemp
from Sensor_Humedad import SensorHumedad
from Luz import Luz
from Ventilador import Ventilador
from Sensor import Sensor
from Actuador import Actuador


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

