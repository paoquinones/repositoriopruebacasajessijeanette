texto = input("Ingrese un texto")
frecuencias = {}
palabras = texto.split()
for palabra in palabras:
    frecuencias[palabra] = frecuencias.get(palabra, 0) + 1
    print(frecuencias[palabra])

print(f"Palabras: {frecuencias.keys()}")
print(f"Número de menciones de palabras: {frecuencias.values()}")

for palabra, frecuencia in frecuencias.items():
    print(f"La palabra {palabra} aparece {frecuencia} veces")

for llave in frecuencias.keys():
    print(f"La palabra {llave} aparece {frecuencias[llave]} veces")

# Comentario
