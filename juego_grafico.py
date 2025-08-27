import pygame

# 1. Inicializar Pygame
pygame.init()

# 2. Configurar la ventana
ancho_pantalla = 800
alto_pantalla = 600
pantalla = pygame.display.set_mode((ancho_pantalla, alto_pantalla))
pygame.display.set_caption("Mi Primer RPG Gráfico")

# 3. Cargar imágenes
# Necesitas una imagen para tu personaje, guárdala en la misma carpeta del script.
# Por ejemplo, una imagen llamada 'personaje.png'
# Si no tienes una, puedes crear un cuadro de color por ahora
try:
    personaje_imagen = pygame.image.load("personaje.png")
except pygame.error:
    print("No se encontró la imagen 'personaje.png'. Creando un cuadro rojo en su lugar.")
    personaje_imagen = pygame.Surface((50, 50))
    personaje_imagen.fill((255, 0, 0)) # Rojo

# 4. Posición inicial del personaje
posicion_x = 375
posicion_y = 275

# Bucle principal del juego
ejecutando = True
while ejecutando:
    # 5. Manejar eventos
    for evento in pygame.event.get():
        # Si el usuario cierra la ventana, sal del bucle
        if evento.type == pygame.QUIT:
            ejecutando = False
            
    # 6. Dibujar en la pantalla
    # Limpiar la pantalla con un color (en este caso, gris claro)
    pantalla.fill((200, 200, 200))
    
    # Dibujar la imagen del personaje en la posición
    pantalla.blit(personaje_imagen, (posicion_x, posicion_y))
    
    # 7. Actualizar la pantalla para mostrar lo que hemos dibujado
    pygame.display.flip()

# 8. Salir de Pygame
pygame.quit()