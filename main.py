import random
import time

class Personaje:
    def __init__(self, nombre):
        self.nombre = nombre
        self.nivel = 1
        self.vida_max = 100
        self.vida_actual = 100
        self.ataque = 10
        self.defensa = 5
        self.experiencia = 0
        self.experiencia_necesaria = 50
        self.inventario = {"Poción de vida": 3, "Poción de fuerza": 1, "Elixir": 0}
        self.ubicacion = "Planta Baja"
        self.efecto_fuerza = 0  # Turnos restantes para efecto de fuerza
    
    def atacar(self, enemigo):
        danio_base = self.ataque
        # Aplicar bonus de fuerza si está activo
        if self.efecto_fuerza > 0:
            danio_base += 5
            self.efecto_fuerza -= 1
            
        danio = max(1, danio_base - enemigo.defensa // 2)
        enemigo.vida_actual -= danio
        print(f"¡Atacas a {enemigo.nombre} y le causas {danio} puntos de daño!")
        if self.efecto_fuerza > 0:
            print(f"Bonus de fuerza activo (+5 ataque) por {self.efecto_fuerza} turnos más")
        return danio
    
    def usar_pocion(self):
        if self.inventario["Poción de vida"] > 0:
            curacion = 30
            self.vida_actual = min(self.vida_max, self.vida_actual + curacion)
            self.inventario["Poción de vida"] -= 1
            print(f"Usas una poción de vida y recuperas {curacion} puntos de salud.")
            print(f"Vida actual: {self.vida_actual}/{self.vida_max}")
            return True
        else:
            print("No tienes pociones de vida en tu inventario.")
            return False
    
    def usar_pocion_fuerza(self):
        if self.inventario["Poción de fuerza"] > 0:
            self.efecto_fuerza = 3
            self.inventario["Poción de fuerza"] -= 1
            print("¡Usas una poción de fuerza! Tu ataque aumenta +5 por 3 turnos.")
            return True
        else:
            print("No tienes pociones de fuerza en tu inventario.")
            return False
    
    def usar_elixir(self):
        if self.inventario["Elixir"] > 0:
            curacion = self.vida_max // 2
            self.vida_actual = min(self.vida_max, self.vida_actual + curacion)
            self.inventario["Elixir"] -= 1
            print(f"Usas un elixir y recuperas {curacion} puntos de salud.")
            print(f"Vida actual: {self.vida_actual}/{self.vida_max}")
            return True
        else:
            print("No tienes elixires en tu inventario.")
            return False
    
    def subir_nivel(self):
        if self.experiencia >= self.experiencia_necesaria:
            self.nivel += 1
            self.vida_max += 20
            self.vida_actual = self.vida_max
            self.ataque += 5
            self.defensa += 3
            self.experiencia -= self.experiencia_necesaria
            self.experiencia_necesaria = int(self.experiencia_necesaria * 1.5)
            
            print(f"¡Felicidades! Has subido al nivel {self.nivel}!")
            print(f"Vida máxima: {self.vida_max}")
            print(f"Ataque: {self.ataque}")
            print(f"Defensa: {self.defensa}")
            return True
        return False
    
    def mostrar_estado(self):
        print(f"\n--- Estado de {self.nombre} ---")
        print(f"Nivel: {self.nivel}")
        print(f"Vida: {self.vida_actual}/{self.vida_max}")
        print(f"Experiencia: {self.experiencia}/{self.experiencia_necesaria}")
        print(f"Ataque: {self.ataque} | Defensa: {self.defensa}")
        if self.efecto_fuerza > 0:
            print(f"Bonus de fuerza activo (+5 ataque) por {self.efecto_fuerza} turnos")
        print("Inventario:", self.inventario)

class Enemigo:
    def __init__(self, nombre, vida, ataque, defensa, experiencia, es_jefe=False):
        self.nombre = nombre
        self.vida_actual = vida
        self.vida_max = vida
        self.ataque = ataque
        self.defensa = defensa
        self.experiencia = experiencia
        self.es_jefe = es_jefe
    
    def atacar(self, personaje):
        danio = max(1, self.ataque - personaje.defensa // 2)
        personaje.vida_actual -= danio
        print(f"¡{self.nombre} te ataca y te causa {danio} puntos de daño!")
        return danio

def mostrar_opciones_combate():
    print("\n¿Qué deseas hacer?")
    print("1. Atacar")
    print("2. Usar poción de vida")
    print("3. Usar poción de fuerza")
    print("4. Usar elixir")
    print("5. Huir")

def combate(jugador, enemigo):
    print(f"\n¡Te enfrentas a {enemigo.nombre}!")
    if enemigo.es_jefe:
        print("¡ES UN JEFE!")
    
    while jugador.vida_actual > 0 and enemigo.vida_actual > 0:
        print(f"\n{jugador.nombre}: {jugador.vida_actual}/{jugador.vida_max} HP")
        print(f"{enemigo.nombre}: {enemigo.vida_actual}/{enemigo.vida_max} HP")
        
        mostrar_opciones_combate()
        
        try:
            accion = int(input("Elige una opción (1-5): "))
        except ValueError:
            print("Opción no válida. El enemigo te ataca mientras dudas.")
            enemigo.atacar(jugador)
            if jugador.vida_actual <= 0:
                print("¡Has sido derrotado!")
                return False
            continue
        
        if accion == 1:  # Atacar
            jugador.atacar(enemigo)
            if enemigo.vida_actual <= 0:
                print(f"¡Has derrotado a {enemigo.nombre}!")
                jugador.experiencia += enemigo.experiencia
                print(f"Obtienes {enemigo.experiencia} puntos de experiencia.")
                
                # Posible drop de items
                if random.random() < 0.4:  # 40% de probabilidad
                    jugador.inventario["Poción de vida"] = jugador.inventario.get("Poción de vida", 0) + 1
                    print("¡El enemigo soltó una Poción de vida!")
                
                if enemigo.es_jefe and random.random() < 0.7:  # 70% de probabilidad para jefes
                    jugador.inventario["Elixir"] = jugador.inventario.get("Elixir", 0) + 1
                    print("¡El jefe soltó un Elixir!")
                
                if jugador.subir_nivel():
                    print("¡Has subido de nivel!")
                return True
            
            # Turno del enemigo
            enemigo.atacar(jugador)
            if jugador.vida_actual <= 0:
                print("¡Has sido derrotado!")
                return False
                
        elif accion == 2:  # Usar poción de vida
            if jugador.usar_pocion():
                # Después de usar la poción, el enemigo ataca
                enemigo.atacar(jugador)
                if jugador.vida_actual <= 0:
                    print("¡Has sido derrotado!")
                    return False
                    
        elif accion == 3:  # Usar poción de fuerza
            if jugador.usar_pocion_fuerza():
                # Después de usar la poción, el enemigo ataca
                enemigo.atacar(jugador)
                if jugador.vida_actual <= 0:
                    print("¡Has sido derrotado!")
                    return False
                    
        elif accion == 4:  # Usar elixir
            if jugador.usar_elixir():
                # Después de usar el elixir, el enemigo ataca
                enemigo.atacar(jugador)
                if jugador.vida_actual <= 0:
                    print("¡Has sido derrotado!")
                    return False
                    
        elif accion == 5:  # Huir
            if random.random() < 0.5:  # 50% de probabilidad de huir
                print("Logras huir del combate.")
                return True
            else:
                print("No logras huir. El enemigo te ataca.")
                enemigo.atacar(jugador)
                if jugador.vida_actual <= 0:
                    print("¡Has sido derrotado!")
                    return False
        else:
            print("Opción no válida. El enemigo te ataca mientras dudas.")
            enemigo.atacar(jugador)
            if jugador.vida_actual <= 0:
                print("¡Has sido derrotado!")
                return False
    
    return True

def piso_1(jugador):
    jugador.ubicacion = "Piso 1"
    print("\n" + "="*50)
    print("          PISO 1 - LOS FUNDAMENTOS")
    print("="*50)
    print("Te encuentras en el primer piso de la torre.")
    print("Un lugar sencillo con paredes de piedra y antorchas que iluminan el camino.")
    print("Ves una puerta al norte que lleva al siguiente nivel.")
    print("Un slime verde y gelatinoso bloquea tu camino.")
    
    input("\nPresiona Enter para continuar...")
    
    # Primer combate
    slime = Enemigo("Slime Verde", 30, 5, 2, 20)
    victoria = combate(jugador, slime)
    
    if not victoria:
        return False
    
    print("\nTras derrotar al slime, puedes continuar hacia el siguiente piso.")
    print("Encuentras una poción de vida en el suelo y la guardas en tu inventario.")
    jugador.inventario["Poción de vida"] += 1
    
    input("\nPresiona Enter para subir al siguiente piso...")
    return True

def piso_2(jugador):
    jugador.ubicacion = "Piso 2"
    print("\n" + "="*50)
    print("          PISO 2 - PRIMEROS DESAFÍOS")
    print("="*50)
    print("Has llegado al segundo piso. El ambiente es similar al primero,")
    print("pero notas que hay más escombros y el camino es un poco más complicado.")
    print("Dos slimes azules se acercan lentamente hacia ti.")
    
    input("\nPresiona Enter para continuar...")
    
    # Combate con dos slimes
    slime1 = Enemigo("Slime Azul", 35, 6, 3, 25)
    victoria = combate(jugador, slime1)
    
    if not victoria:
        return False
    
    print("\nDespués de derrotar al primer slime, el segundo se acerca rápidamente.")
    input("Presiona Enter para enfrentarte al segundo slime...")
    
    slime2 = Enemigo("Slime Azul", 35, 6, 3, 25)
    victoria = combate(jugador, slime2)
    
    if not victoria:
        return False
    
    print("\nHas derrotado a ambos slimes. El camino hacia el siguiente piso está despejado.")
    print("Encuentras un pequeño cofre con una poción adicional.")
    jugador.inventario["Poción de vida"] += 1
    
    input("\nPresiona Enter para subir al siguiente piso...")
    return True

def piso_3(jugador):
    jugador.ubicacion = "Piso 3"
    print("\n" + "="*50)
    print("          PISO 3 - PRIMER JEFE")
    print("="*50)
    print("El tercer piso es más amplio que los anteriores.")
    print("En el centro de la habitación, un slime gigante de color rojo se mueve lentamente.")
    print("Parece ser el líder de los slimes que has enfrentado hasta ahora.")
    
    input("\nPresiona Enter para continuar...")
    
    # Combate con el jefe del piso 3
    slime_rojo = Enemigo("Slime Rojo Gigante", 80, 10, 5, 60, True)
    victoria = combate(jugador, slime_rojo)
    
    if not victoria:
        return False
    
    print("\n¡Has derrotado al Slime Rojo Gigante!")
    print("Como recompensa, encuentras un cofre con una armadura mejorada.")
    print("¡Tu defensa aumenta permanentemente!")
    jugador.defensa += 5
    
    print("\nUna escalera aparece frente a ti, llevando al cuarto piso.")
    input("Presiona Enter para subir al siguiente piso...")
    return True

def piso_4(jugador):
    jugador.ubicacion = "Piso 4"
    print("\n" + "="*50)
    print("          PISO 4 - NUEVOS ENEMIGOS")
    print("="*50)
    print("El cuarto piso presenta un cambio notable en la decoración.")
    print("Las paredes están adornadas con tapices antiguos y el aire es más frío.")
    print("Un esqueleto armado con una espaya oxidada se acerca haciendo ruido.")
    
    input("\nPresiona Enter para continuar...")
    
    # Combate con esqueleto
    esqueleto = Enemigo("Esqueleto Guerrillero", 50, 12, 8, 40)
    victoria = combate(jugador, esqueleto)
    
    if not victoria:
        return False
    
    print("\nTras derrotar al esqueleto, exploras la habitación.")
    print("Encuentras una poción de fuerza en un rincón.")
    jugador.inventario["Poción de fuerza"] += 1
    print("¡Has obtenido una poción de fuerza! Aumenta tu ataque temporalmente.")
    
    input("\nPresiona Enter para subir al siguiente piso...")
    return True

def piso_5(jugador):
    jugador.ubicacion = "Piso 5"
    print("\n" + "="*50)
    print("          PISO 5 - LABERINTO OSCURO")
    print("="*50)
    print("El quinto piso está sumido en una penumbra casi total.")
    print("Solo pequeñas grietas en el techo dejan pasar algo de luz.")
    print("Dos pares de ojos rojos brillan en la oscuridad...")
    
    input("\nPresiona Enter para continuar...")
    
    # Combate con murciélagos gigantes
    murcielago1 = Enemigo("Murciélago Gigante", 40, 15, 4, 35)
    victoria = combate(jugador, murcielago1)
    
    if not victoria:
        return False
    
    print("\nEl segundo murciélago se lanza hacia ti desde las sombras.")
    input("Presiona Enter para continuar...")
    
    murcielago2 = Enemigo("Murciélago Gigante", 40, 15, 4, 35)
    victoria = combate(jugador, murcielago2)
    
    if not victoria:
        return False
    
    print("\nAl derrotar a los murciélagos, encuentras un altar con dos pociones.")
    jugador.inventario["Poción de vida"] += 2
    print("¡Has obtenido 2 pociones de vida!")
    
    input("\nPresiona Enter para subir al siguiente piso...")
    return True

def piso_6(jugador):
    jugador.ubicacion = "Piso 6"
    print("\n" + "="*50)
    print("          PISO 6 - SALA DE LOS ESPECTROS")
    print("="*50)
    print("Una niebla fría y espesa llena este piso.")
    print("Formas translúcidas flotan en el aire, emitiendo lamentos tenues.")
    print("Un espectro se materializa frente a ti, extendiendo sus garras etéreas.")
    
    input("\nPresiona Enter para continuar...")
    
    # Combate con espectro
    espectro = Enemigo("Espectro Lamentable", 70, 18, 6, 50)
    victoria = combate(jugador, espectro)
    
    if not victoria:
        return False
    
    print("\nAl disiparse el espectro, deja caer un objeto brillante.")
    jugador.inventario["Poción de fuerza"] += 1
    print("¡Has obtenido una poción de fuerza!")
    
    input("\nPresiona Enter para subir al siguiente piso...")
    return True

def piso_7(jugador):
    jugador.ubicacion = "Piso 7"
    print("\n" + "="*50)
    print("          PISO 7 - GUARDIANES DE PIEDRA")
    print("="*50)
    print("Este piso parece una cantera abandonada.")
    print("Estatuas de piedra adornan los laterales de la sala.")
    print("De repente, dos de las estatuas cobran vida, desprendiendo polvo de piedra.")
    
    input("\nPresiona Enter para continuar...")
    
    # Combate con gólems de piedra
    golem1 = Enemigo("Gólem de Piedra", 90, 16, 12, 55)
    victoria = combate(jugador, golem1)
    
    if not victoria:
        return False
    
    print("\nLa segunda estatua se activa, emitiendo un sonido de roca rozando roca.")
    input("Presiona Enter para continuar...")
    
    golem2 = Enemigo("Gólem de Piedra", 90, 16, 12, 55)
    victoria = combate(jugador, golem2)
    
    if not victoria:
        return False
    
    print("\nAl destruir los gólems, encuentras un cofre oculto detrás de donde estaban.")
    jugador.inventario["Elixir"] += 1
    print("¡Has obtenido un elixir! Cura una gran cantidad de salud.")
    
    input("\nPresiona Enter para subir al siguiente piso...")
    return True

def piso_8(jugador):
    jugador.ubicacion = "Piso 8"
    print("\n" + "="*50)
    print("          PISO 8 - LA PREPARACIÓN")
    print("="*50)
    print("Llegas a una sala tranquila, bien iluminada por cristales en el techo.")
    print("Una fuente de agua cristalina emana una energía curativa.")
    print("Pero un guardián celestial protege este lugar de descanso.")
    
    input("\nPresiona Enter para continuar...")
    
    # Combate con guardián celestial
    guardian = Enemigo("Guardián Celestial", 100, 20, 10, 70, True)
    victoria = combate(jugador, guardian)
    
    if not victoria:
        return False
    
    print("\nTras derrotar al guardián, puedes beber de la fuente curativa.")
    print("¡Recuperas toda tu salud y aumentas tu vida máxima!")
    jugador.vida_actual = jugador.vida_max
    jugador.vida_max += 30
    print(f"Vida máxima aumentada a {jugador.vida_max}")
    
    input("\nPresiona Enter para subir al siguiente piso...")
    return True

def piso_9(jugador):
    jugador.ubicacion = "Piso 9"
    print("\n" + "="*50)
    print("          PISO 9 - EL DRAGÓN DORMIDO")
    print("="*50)
    print("Una calor sofocante te recibe en este piso.")
    print("Montañas de oro y joyas se acumulan en los rincones.")
    print("En el centro, un dragón rojo duerme profundamente...")
    print("Pero se despierta al sentir tu presencia!")
    
    input("\nPresiona Enter para continuar...")
    
    # Combate con dragón
    dragon = Enemigo("Dragón Rojo", 150, 25, 15, 100, True)
    victoria = combate(jugador, dragon)
    
    if not victoria:
        return False
    
    print("\n¡Has derrotado al dragón! Entre el tesoro encuentras objetos valiosos.")
    jugador.inventario["Poción de vida"] += 3
    jugador.inventario["Poción de fuerza"] += 2
    jugador.inventario["Elixir"] += 1
    print("¡Has obtenido 3 pociones de vida, 2 de fuerza y 1 elixir!")
    
    # Mejora permanente por derrotar al dragón
    jugador.ataque += 10
    print("¡Al bañarte en la sangre de dragón, tu ataque aumenta permanentemente +10!")
    
    input("\nPresiona Enter para subir al último piso...")
    return True

def piso_10(jugador):
    jugador.ubicacion = "Piso 10"
    print("\n" + "="*50)
    print("          PISO 10 - EL JEFE FINAL")
    print("="*50)
    print("Has llegado a la cima de la torre.")
    print("Un trono de huesos y sombras domina la sala.")
    print("La atmósfera se densifica y una figura emerge de las tinieblas...")
    print("¡Es el Señor de la Torre, el ser que controla todo este lugar!")
    
    input("\nPresiona Enter para continuar...")
    
    # Combate con el jefe final
    jefe_final = Enemigo("Señor de la Torre", 200, 30, 20, 200, True)
    victoria = combate(jugador, jefe_final)
    
    if not victoria:
        return False
    
    print("\n" + "="*50)
    print("          ¡FELICIDADES!")
    print("="*50)
    print("¡Has derrotado al Señor de la Torre!")
    print("La torre comienza a desmoronarse a tu alrededor.")
    print("Corres hacia la salida mientras todo colapsa detrás de ti.")
    print("Finalmente, emerges victorioso a la luz del día.")
    print("\n¡HAS COMPLETADO EL JUEGO!")
    
    return True

def main():
    print("="*50)
    print("       RPG DE TORRE DE 10 PISOS")
    print("="*50)
    
    nombre = input("¿Cuál es el nombre de tu personaje? ")
    jugador = Personaje(nombre)
    
    print(f"\nBienvenido, {jugador.nombre}. Te encuentras al pie de una misteriosa torre de 10 pisos.")
    print("Tu misión es alcanzar la cima y enfrentar lo que haya en el último piso.")
    print("Cada piso presentará nuevos desafíos y enemigos más fuertes.")
    print("¡Buena suerte!")
    
    input("\nPresiona Enter para entrar a la torre...")
    
    # Secuencia de pisos
    pisos = [
        piso_1, piso_2, piso_3, piso_4, piso_5,
        piso_6, piso_7, piso_8, piso_9, piso_10
    ]
    
    for i, piso_func in enumerate(pisos, 1):
        if not piso_func(jugador):
            print(f"\nHas sido derrotado en el piso {i}. Game Over.")
            break
        
        if i < len(pisos):
            print(f"\Has superado el piso {i}. Prepárate para el siguiente.")
            jugador.mostrar_estado()
    else:
        print("\n¡Felicidades! Has completado todos los pisos de la torre.")
    
    print("\n" + "="*50)
    print("         ESTADO FINAL")
    print("="*50)
    jugador.mostrar_estado()

if __name__ == "__main__":
    main()