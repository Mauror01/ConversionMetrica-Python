# Paso 1: Solicitar al usuario las medidas de la pieza del mueble en cms.

medidas_en_cms = float(input("Por favor, ingrese las medidas de la pieza del mueble en centímetros: "))

# Paso 2: Convertir las medidad de cms a pulgadas.

medidas_en_pulgadas = medidas_en_cms / 2.54

#Paso 3: Mostrar las medidas convertidas en pulgadas al usuario.

print("Las medidas de la pieza del mueble en pulgadas son: ", medidas_en_pulgadas)