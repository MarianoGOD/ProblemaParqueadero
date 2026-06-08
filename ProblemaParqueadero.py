import random
import matplotlib.pyplot as plt

# 1. PARAMETROS DEL MODELO
# Tiempos de servicio por tipo de usuario en minutos
medias_servicio = {'rapido': 1, 'normal': 3, 'lento': 4, 'muy_lento': 6}

def simular_parqueadero(num_usuarios):
    # 3 cajeros, aqui guardamos en que minuto se desocupa cada uno
    cajeros_fin = [0, 0, 0] 
    
    tiempo_actual = 0
    tiempos_sistema = []
    
    # Para guardar estadisticas
    tiempos_cajeros = {0: [], 1: [], 2: []}
    conteo_tipos = {'rapido': 0, 'normal': 0, 'lento': 0, 'muy_lento': 0}
    
    for i in range(num_usuarios):
        # Probabilidades para saber que tipo de usuario llega
        # 25% rapido, 20% normal, y 27.5% lento y 27.5% muy lento
        p = random.random()
        if p < 0.25:
            tipo = 'rapido'
            llegada = random.expovariate(1.0 / 3.0)
        elif p < 0.45:
            tipo = 'normal'
            llegada = random.expovariate(1.0 / 3.0)
        elif p < 0.725:
            tipo = 'lento'
            llegada = random.expovariate(1.0 / 5.0)
        else:
            tipo = 'muy_lento'
            llegada = random.expovariate(1.0 / 7.0)
            
        conteo_tipos[tipo] += 1
        tiempo_actual += llegada
        
        # El usuario es inteligente, se va al cajero que se desocupe mas rapido
        cajero_idx = cajeros_fin.index(min(cajeros_fin))
        
        # Tiempo que demora pagando en el cajero
        t_servicio = random.expovariate(1.0 / medias_servicio[tipo])
        tiempos_cajeros[cajero_idx].append(t_servicio)
        
        # Se calcula cuando entra y cuando sale
        inicio = max(tiempo_actual, cajeros_fin[cajero_idx])
        fin = inicio + t_servicio
        cajeros_fin[cajero_idx] = fin
        
        # Tiempo total que sufrio el usuario desde que llego hasta que pago
        t_sistema = fin - tiempo_actual
        tiempos_sistema.append(t_sistema)
        
    return tiempos_sistema, tiempos_cajeros, conteo_tipos

# Se ejecuta con 2000 usuarios para tener buenos datos
total_usuarios = 2000
tiempos_sis, tiempos_caj, conteo = simular_parqueadero(total_usuarios)

# 2. Se identifica el promedio movil 
promedios = []
suma = 0
for i, t in enumerate(tiempos_sis):
    suma += t
    promedios.append(suma / (i + 1))

# Se grafica con el estado transitorio para ver como se estabiliza el sistema
plt.figure(figsize=(10, 4))
plt.plot(promedios, color='blue', label='Promedio de tiempo')
plt.title('Identificacion del Estado estable con estado transitorio')
plt.xlabel('Cantidad de usuarios que han pasado')
plt.ylabel('Tiempo Promedio en el sistema')
plt.legend()
plt.show()

# 3. Se elimina el estado transitorio y se limpian los primeros 300 datos
corte = 300
tiempos_estables = tiempos_sis[corte:]

promedios_limpios = []
suma_limpia = 0
for i, t in enumerate(tiempos_estables):
    suma_limpia += t
    promedios_limpios.append(suma_limpia / (i + 1))

# Se grafica el despues sin el estado transitorio 
plt.figure(figsize=(10, 4))
plt.plot(range(corte, total_usuarios), promedios_limpios, color='green', label='Promedio Estable')
plt.title('Despues: Modelo en Estado estable sin estado transitorio')
plt.xlabel('Cantidad de usuarios')
plt.ylabel('Tiempo Promedio')
plt.legend()
plt.show()

# 4. Se imprimen los resultados
print("--- DATOS PARA EL REPORTE ---")
promedio_por_cajero = {}
for c_id, tiempos in tiempos_caj.items():
    promedio_por_cajero[c_id] = sum(tiempos) / len(tiempos)

cajero_min = min(promedio_por_cajero, key=promedio_por_cajero.get)
cajero_max = max(promedio_por_cajero, key=promedio_por_cajero.get)

print("Cajero con MENOR tiempo de atencion: Cajero", cajero_min + 1)
print("Cajero con MAYOR tiempo de atencion: Cajero", cajero_max + 1)

print("\nPromedio de usuarios de cada tipo (por cada cajero):")
for tipo, cantidad in conteo.items():
    print(f" - Usuario {tipo}: {int(cantidad / 3)}")
