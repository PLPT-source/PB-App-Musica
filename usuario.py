

class Usuario:
    
    def __init__(self, nombre, correo, premium):
        self.nombre= nombre
        self.correo= correo
        self.premium= premium
        
        self.playlist= []
    
    #crear una nueva playlist
    
    def crear_playlist(self, playlist):
        self.playlist.append(playlist)
        
        print(f"la playlist {playlist.nombre}"
              f"fue creada por {self.nombre}")
        
    def mostrar_informacion(self):
        print("\n ---Usuario---")
        print(f"Nombre: {self.nombre}")
        print(f"Correp: {self.correo}")
        
        if self.premium:
            print("tipo de cuenta: premium")
        else:
            print("tipo de cuenta: gratuita")