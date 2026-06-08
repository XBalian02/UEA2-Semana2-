class Personaje:
    def __init__(self, nombre, habilidad, debilidad):
        self.nombre = nombre 
        self.habilidad = habilidad
        self.debilidad = debilidad
        
    def accion(self):
        if self.nombre == "Superman":
            print(self.nombre + ": Su debilidad es la " + self.debilidad + " y le da el patatus")
        else:
            print(self.nombre + ": Por ser " + self.debilidad + " odia a Superman")

    

heroe=Personaje ("Superman", "Fuerte" , "Zanahorias")
villano=Personaje ("Lex Luthor", "Inteligente" , "Calvo")

heroe.accion()
villano.accion()

