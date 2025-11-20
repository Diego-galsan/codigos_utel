


n = input("Ingrese los alumnos que quiera: ")
 
for i in range(int(n)):
    nombre = input("Ingrese su nombre: ")
    edad = input("Ingrese su edad: ")
    print("Hola mi nombre es " + nombre + " y tengo " + edad + " años.")
    print("Cuantos años tendran en 5 años?")
    edad_futura = int(edad) + 5
    print("Tu edad futura sera ",edad_futura)