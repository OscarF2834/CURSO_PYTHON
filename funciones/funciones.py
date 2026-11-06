#las funciones son bloques de codigo reutilizable.

def nombreFuncion():
    print("Hola Mundo")
    
nombreFuncion()

#El sistema de un auto, las cosas basicas de un auto
#estado = 1 encendido y estado = 0 es apagado

def encender(estado):
    if estado == 1:
        print("El auto ya esta encendido")
    else:
        print("Auto encendido")
        
def apagar(estado):
    if estado == 1:
        print("Apagando auto... Auto apagado")
    else:
        print("El auto no se puede apagar, porque ya esta apagado")

def avanzar(estado):
    if estado == 1:
        print("Auto en marcha...")
    else:
        print("El auto esta apagado")  
        
def frenar():
    print("Usted esta usando el freno")
    
def control(estado):
    if estado == 1:
        apagar(1)
    else:
        encender(1)     
