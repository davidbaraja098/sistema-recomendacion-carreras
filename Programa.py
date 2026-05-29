print("===================================================")
print("     SISTEMA DE RECOMENDACIÓN DE CARRERAS")
print("===================================================")

# Preguntas
mate = input("¿Te gustan las matemáticas? (si/no): ").lower()
tecnologia = input("¿Te interesa la tecnología? (si/no): ").lower()
programar = input("¿Te gusta programar? (si/no): ").lower()
logica = input("¿Te gusta resolver problemas lógicos? (si/no): ").lower()
ayudar = input("¿Te gusta ayudar a las personas? (si/no): ").lower()
salud = input("¿Te interesa la medicina o la salud? (si/no): ").lower()
creativo = input("¿Te consideras creativo? (si/no): ").lower()
dibujar = input("¿Te gusta dibujar o diseñar? (si/no): ").lower()
negocios = input("¿Te gustan los negocios? (si/no): ").lower()
administrar = input("¿Te gustaría administrar empresas? (si/no): ").lower()
construccion = input("¿Te interesan las construcciones? (si/no): ").lower()
equipo = input("¿Te gusta trabajar en equipo? (si/no): ").lower()
investigar = input("¿Te gusta investigar? (si/no): ").lower()
comunicacion = input("¿Te gusta comunicarte con otras personas? (si/no): ").lower()
emprender = input("¿Te gustaría crear proyectos o emprendimientos? (si/no): ").lower()

print("\n===================================================")
print("        RESULTADO DE LA RECOMENDACIÓN")
print("===================================================")

# Árbol de decisión

if programar == "si" and tecnologia == "si" and logica == "si":
    print("Carrera recomendada: Ingeniería en Sistemas")

elif ayudar == "si" and salud == "si":
    print("Carrera recomendada: Medicina o Enfermería")

elif creativo == "si" and dibujar == "si":
    print("Carrera recomendada: Diseño Gráfico")

elif construccion == "si" and mate == "si":
    print("Carrera recomendada: Ingeniería Civil")

elif negocios == "si" and administrar == "si":
    print("Carrera recomendada: Administración de Empresas")

elif comunicacion == "si" and creativo == "si":
    print("Carrera recomendada: Comunicación Social")

elif emprender == "si" and negocios == "si":
    print("Carrera recomendada: Marketing")

else:
    print("No se encontró una carrera específica.")
    print("Te recomendamos explorar más áreas profesionales.")

print("\nGracias por utilizar el sistema.")