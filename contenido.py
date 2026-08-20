class Contenido:
    def __init__(self, titulo, duracion):
        self.titulo= titulo
        self.duracion= duracion
        
    def Reproducir(self):
        print(f"reproduciendo cancion/podcast{self.titulo}")
        print(f"duracion: {self.duracion} minutos")
        
    def Mostrar_informacion(self):
        print(f"titulo: {self.titulo}")
        print(f"duracion: {self.duracion} minutos")