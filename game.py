from speech import transcribir
from googletrans import Translator
import random
#Crear un diccionario con 3 nieveles de palabras en ingles

translator = Translator()

dictionary_es = {
    "facil": ["sol", "pan", "gato", "mesa", "luna"],
    "intermedio": ["casa", "perro", "pelota", "camino", "libro"],
    "dificil": ["ventana", "escuela", "computadora", "bicicleta", "mariposa"] }


def play(nivel):

    palabras = dictionary_es.get(nivel, [])
    #for palabra in dictionary_e[nivel]:
        #palabras.append(palabra)
    if not palabras:
        print ("La dificultad seleccionada es erronea")
        return 
    #if nivel not in dictionary_e.keys():
        #print ("La dificultad seleccionada es erronea")
        #return
    puntos = 0

    for i in range(3):
        palabra_azar = random.choice(palabras)
        print("Por favor, pronuncie esta palabra: ", palabra_azar)
        print("Habla ahora......")

        palabra_grab = transcribir()
        translated = translator.translate(palabra_azar, dest='en')

        #while palabra_grab == "Error":
            #palabra_grab = transcribir()
        if palabra_grab.lower() == translated:
            print("Correcto! ")
            puntos += 1
        else:
            print("Dijiste: ", palabra_grab)
            print("Traducción: ", translated.text)
            print("Fallaste :c")
    print("El juego termino, tus puntos: ", puntos)



print("Bienvenido/a a Speak Right\n")
print("Tendrás que pronunciar la palabra en español a ingles, recibirás puntos cada vez que aciertes. Evita decir palabras extra y ten cuidado, solo tienes 3 vidas.")
#idioma = input("seleccione un idioma: ")


nivel = input("Seleccione un nivel: [facil]-[intermedio]-[dificil]")
play(nivel.lower())

        
        

