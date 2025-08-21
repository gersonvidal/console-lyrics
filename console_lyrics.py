import time

# Colores ANSI
BLANCO = "\033[37m"
ROJO = "\033[91m"
VERDE = "\033[32m"
AMARILLO = "\033[93m"
AZUL = "\033[34m"
MAGENTA = "\033[95m"
CYAN = "\033[36m"

def escribir_texto(texto, tiempo_total_por_texto, color, salto_de_linea, tiempo_de_espera_final):
    tiempo_de_espera_por_letra = tiempo_total_por_texto / len(texto)
    
    print(color, end = "")
    
    for letra in texto:
        time.sleep(tiempo_de_espera_por_letra)
        print(letra, end = "", flush = True)
    
    if salto_de_linea:
        print()
        
    if tiempo_de_espera_final:
        time.sleep(tiempo_de_espera_final)
    
# (texto, tiempo_total_por_texto, color, salto_de_linea, tiempo_de_espera_final)
# el tiempo es en segundos
letra_rock_that_body = [
    ("I wanna da-", 0.9, AMARILLO, True, None),
    ("I wanna dance in the lights...", 2.5, AMARILLO, True, 0.15),
    ("I wanna ro-", 0.98, AMARILLO, True, 0.25),
    ("I wanna rock your body", 2.2, AMARILLO, True, 0.3),
    ("I wanna go", 1, AMARILLO, True, None),
    ("I wanna go for a ride...", 2.45, AMARILLO, True, 0.28),
    ("Hop in the music and", 1.77, AMARILLO, True, 0.15),
    ("Rock your body", 1.65, AMARILLO, True, 0.30),
    ("Rock that body", 1, AMARILLO, True, None),
    ("Come on, come on", 1, AMARILLO, True, None),
    ("Rock that body", 1, AMARILLO, True, None),
    ("(Rock your body)", 1, CYAN, True, None),
    ("Rock that body", 1, AMARILLO, True, None),
    ("Come on, come on", 0.7, AMARILLO, True, None),
    ("Rock ", 0.3, CYAN, False, None),
    ("that ", 0.5, MAGENTA, False, None),
    ("body", 0.9, MAGENTA, False, None)
]

letra_perlas_negras = [
    ("Perlas negras con ", 1, AMARILLO, False, None),
    ("Red", 0.5, ROJO, False, None),
    ("Bull", 0.5, BLANCO, True, 0.3),
    ("Que no falte la actitud", 2.2, AMARILLO, True, 0.3),
    ("El amorrr pal ataurrr", 2.25, AMARILLO, True, None),
    ("Sepsi dance", 1, CYAN, True, None),
    ("Se pega un touuuur", 1.77, AMARILLO, True, 0.15),
]

for texto, tiempo_total_por_texto, color, salto_de_linea, tiempo_de_espera_final in letra_rock_that_body:
    escribir_texto(texto, tiempo_total_por_texto, color, salto_de_linea, tiempo_de_espera_final)