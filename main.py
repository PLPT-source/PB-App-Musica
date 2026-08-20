from contenido import Contenido
from cancion import Cancion
from podcast import Podcast
from artista import Artista

def main():
    pass

    #CREAR CANCION
    cancion_uno = Cancion("beat it", 4.50, "pop")
    cancion_dos = Cancion("bad", 3.25, "pop")
    
    #CREAR PODCAST
    podcast_uno = Podcast("ultima luna", 35, "comedia", 15)
    
    #CREAR ARTISTA
    nuevo_artista = Artista("Michael Jackson", "pop")
    
    #ASOCIAR LAS CANCIONES AL ARTISTA
    nuevo_artista.agregar_cancion(cancion_uno)
    nuevo_artista.agregar_cancion(cancion_dos)
    
    nuevo_artista.mostrar_informacion()

if __name__=="__main__":
    main()