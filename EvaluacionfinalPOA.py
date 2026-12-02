# Nombre: Javier David Montero Alonso
# ID: 1133602464
# Fase 5 Funamentos de Programacion 
# [ID de clientes duracion en segundos numero de clics]

sesiones = [
    [101, 200, 10],
    [102, 50, 2 ],
    [103, 120, 5],
    [104,250, 7],
    [105, 45, 9],
    [106, 190, 9]
 ]
#-------------------------------------
# 2. fucion para clasifiacar el nievl de compromiso
def clasificar_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"
 #----------------------
 # 3. Generar el informe
print("="*40)
print("INFORME DE NIVEL DE COMPROMISO")
print("="*40)
print(f"{'ID Cliente':<12} | {'Clasificacion':<15}")
print("="*40)

for sesion in sesiones:
    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]
    nivel = clasificar_compromiso(duracion, clics)
    print(f"{id_cliente:<12} | {nivel:<15}")

print("="*40)



 
   