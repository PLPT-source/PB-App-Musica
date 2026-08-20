from contenido import Contenido

class Cancion(Contenido):
    def __init__(self, titulo, duracion, genero):
        super().__init__(titulo, duracion)
        self.genero= genero
        
    def Reproducir(self):
        print(f"reproduciendo la cancion...{self.titulo}")
        
    def Mostrar_informacion(self):
        print("\n ---Cancion---")
        print(f"Titulo: {self.titulo}")
        print(f"Duracion {self.duracion}")
        print(f"Genero {self.genero}")