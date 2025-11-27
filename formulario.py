import os

print("*" * 50)
print("*"*15 + " FORMULARIO DE INSCRIPCIONES "  + "*"*15)
print("*" * 50)

nombres = input("Ingrese sus nombre(s): ").lower() 
apellidos = input("Ingrese sus apellido(s): ").lower()
edad = input("Ingrese su edad: ")
pais = input("Ingrese su país: ").title()
curso = input("Ingrese el curso: ").capitalize()

os.system('clear')  # Use 'cls' for Windows

print('Datos ingresados:')
print(f"Nombres: {nombres}")
print(f"Apellidos: {apellidos}")
print(f"Edad: {edad}")
print(f"País: {pais}")
print(f"Curso: {curso}")

with open('incripciones.txt','a') as archivo:
    archivo.write(f"{nombres},{apellidos}, {edad},{pais}, {curso}\n")

print("*"*100)
print(f'Alumno {nombres} registrado en el curso {curso} exitosamente.')