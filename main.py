"""
Programa principal para jugar o simular el problema de Monty Hall.
"""

from monty_hall import JuegoMontyHall
from simulador import SimuladorMontyHall


def jugar_partida_interactiva():
    """Permite al usuario jugar una partida interactiva del juego."""
    print("\n" + "="*60)
    print("🎮 BIENVENIDO AL JUEGO DE MONTY HALL 🎮")
    print("="*60)
    print("\n¡Tienes 3 puertas! Detrás de una hay una deliciosa SALCHIPAPA 🍟")
    print("Las otras dos están vacías. ¡Elige sabiamente!\n")
    
    juego = JuegoMontyHall(num_puertas=3)
    
    # Mostrar puertas iniciales
    print("Puertas disponibles:")
    for i in range(1, 4):
        print(f"  🚪 Puerta {i}")
    
    # Selección inicial
    while True:
        try:
            seleccion = int(input("\n¿Qué puerta eliges? (1-3): "))
            if juego.seleccionar_puerta(seleccion):
                print(f"\n✅ Has elegido la puerta {seleccion}")
                break
            else:
                print("❌ Por favor, elige un número entre 1 y 3")
        except ValueError:
            print("❌ Por favor, ingresa un número válido")
    
    # Monty revela una puerta
    puerta_revelada = juego.revelar_puerta_vacia()
    print(f"\n🎭 Monty Hall revela la puerta {puerta_revelada}...")
    print(f"   Puerta {puerta_revelada}: ❌ Vacía\n")
    
    # Mostrar puertas restantes
    puertas_cerradas = juego.obtener_puertas_cerradas()
    print("Puertas cerradas restantes:")
    for num in puertas_cerradas:
        estado = "← Tu elección actual" if num == juego.puerta_seleccionada else ""
        print(f"  🚪 Puerta {num} {estado}")
    
    # Decisión de cambiar
    print(f"\n🤔 Actualmente has elegido la puerta {juego.puerta_seleccionada}")
    while True:
        decision = input("¿Deseas CAMBIAR de puerta? (s/n): ").lower()
        if decision in ['s', 'n']:
            break
        print("❌ Por favor, responde 's' para sí o 'n' para no")
    
    if decision == 's':
        nueva_puerta = juego.cambiar_seleccion()
        print(f"\n🔄 Has cambiado a la puerta {nueva_puerta}")
    else:
        print(f"\n📌 Mantienes tu elección: puerta {juego.puerta_seleccionada}")
    
    # Resultado final
    input("\nPresiona ENTER para abrir tu puerta final...")
    gano = juego.abrir_puerta_final()
    
    print("\n" + "="*60)
    juego.mostrar_estado()
    print("="*60)
    
    if gano:
        print("\n🎉🎊 ¡FELICIDADES! ¡GANASTE LA SALCHIPAPA! 🍟🎊🎉")
    else:
        print("\n😢 Lo siento, no ganaste esta vez. ¡Inténtalo de nuevo!")
    print()


def menu_simulacion():
    """Menú para ejecutar simulaciones."""
    print("\n" + "="*60)
    print("📊 SIMULACIÓN DEL PROBLEMA DE MONTY HALL")
    print("="*60)
    
    while True:
        try:
            num_simulaciones = int(input("\n¿Cuántas simulaciones deseas ejecutar? (ej: 1000, 10000): "))
            if num_simulaciones > 0:
                break
            print("❌ Por favor, ingresa un número mayor a 0")
        except ValueError:
            print("❌ Por favor, ingresa un número válido")
    
    simulador = SimuladorMontyHall(num_puertas=3)
    simulador.comparar_estrategias(num_simulaciones)


def menu_principal():
    """Menú principal del programa."""
    while True:
        print("\n" + "="*60)
        print("🚪 PROBLEMA DE MONTY HALL - SIMULACIÓN 🚪")
        print("="*60)
        print("\n1. 🎮 Jugar una partida interactiva")
        print("2. 📊 Ejecutar simulación (comparar estrategias)")
        print("3. ❌ Salir")
        
        opcion = input("\nElige una opción (1-3): ")
        
        if opcion == '1':
            jugar_partida_interactiva()
        elif opcion == '2':
            menu_simulacion()
        elif opcion == '3':
            print("\n¡Gracias por jugar! 👋\n")
            break
        else:
            print("\n❌ Opción inválida. Por favor, elige 1, 2 o 3.")


if __name__ == "__main__":
    menu_principal()
