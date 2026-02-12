print("Bienvenido al temporizador")
tiempo_espera = int(input ("¿Cuanto tiempo deseas poner?: "))
while tiempo_espera >= 0:
    import time
    time.sleep(1)
    minutos = tiempo_espera // 60
    segundos = tiempo_espera % 60
    tiempo_espera -= 1
    print(f"Te quedan: {minutos:02}:{segundos:02}")
print("¡¡Tiempo Terminado!!")
