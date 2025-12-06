"""
Módulo para realizar simulaciones del problema de Monty Hall.
"""

from monty_hall import JuegoMontyHall
from typing import Dict


class SimuladorMontyHall:
    """
    Simula múltiples partidas del juego de Monty Hall para obtener estadísticas.
    """
    
    def __init__(self, num_puertas: int = 3):
        """
        Inicializa el simulador.
        
        Args:
            num_puertas: Número de puertas en el juego
        """
        self.num_puertas = num_puertas
    
    def simular(self, num_simulaciones: int, cambiar_puerta: bool) -> Dict[str, float]:
        """
        Simula múltiples juegos y calcula las estadísticas.
        
        Args:
            num_simulaciones: Número de simulaciones a ejecutar
            cambiar_puerta: Si True, simula cambiando de puerta; si False, mantiene la selección
            
        Returns:
            Diccionario con las estadísticas (victorias, derrotas, porcentaje)
        """
        victorias = 0
        
        for _ in range(num_simulaciones):
            juego = JuegoMontyHall(self.num_puertas)
            
            # Seleccionar una puerta aleatoria
            import random
            juego.seleccionar_puerta(random.randint(1, self.num_puertas))
            
            # Monty revela una puerta vacía
            juego.revelar_puerta_vacia()
            
            # Decidir si cambia o no
            if cambiar_puerta:
                juego.cambiar_seleccion()
            
            # Verificar si ganó
            if juego.abrir_puerta_final():
                victorias += 1
        
        derrotas = num_simulaciones - victorias
        porcentaje_victorias = (victorias / num_simulaciones) * 100
        
        return {
            'victorias': victorias,
            'derrotas': derrotas,
            'total': num_simulaciones,
            'porcentaje_victorias': porcentaje_victorias,
            'estrategia': 'Cambiar' if cambiar_puerta else 'Mantener'
        }
    
    def comparar_estrategias(self, num_simulaciones: int) -> None:
        """
        Compara las dos estrategias (cambiar vs mantener) y muestra los resultados.
        
        Args:
            num_simulaciones: Número de simulaciones para cada estrategia
        """
        print(f"\n{'='*60}")
        print(f"SIMULACIÓN DEL PROBLEMA DE MONTY HALL")
        print(f"{'='*60}")
        print(f"Número de puertas: {self.num_puertas}")
        print(f"Simulaciones por estrategia: {num_simulaciones:,}")
        print(f"{'='*60}\n")
        
        # Simular manteniendo la puerta
        resultado_mantener = self.simular(num_simulaciones, cambiar_puerta=False)
        
        print("📌 ESTRATEGIA: MANTENER LA PUERTA INICIAL")
        print(f"   Victorias: {resultado_mantener['victorias']:,} ({resultado_mantener['porcentaje_victorias']:.2f}%)")
        print(f"   Derrotas:  {resultado_mantener['derrotas']:,} ({100 - resultado_mantener['porcentaje_victorias']:.2f}%)")
        print()
        
        # Simular cambiando de puerta
        resultado_cambiar = self.simular(num_simulaciones, cambiar_puerta=True)
        
        print("🔄 ESTRATEGIA: CAMBIAR DE PUERTA")
        print(f"   Victorias: {resultado_cambiar['victorias']:,} ({resultado_cambiar['porcentaje_victorias']:.2f}%)")
        print(f"   Derrotas:  {resultado_cambiar['derrotas']:,} ({100 - resultado_cambiar['porcentaje_victorias']:.2f}%)")
        print()
        
        # Conclusión
        print(f"{'='*60}")
        if resultado_cambiar['porcentaje_victorias'] > resultado_mantener['porcentaje_victorias']:
            diferencia = resultado_cambiar['porcentaje_victorias'] - resultado_mantener['porcentaje_victorias']
            print(f"✅ MEJOR ESTRATEGIA: CAMBIAR DE PUERTA")
            print(f"   Mejora del {diferencia:.2f}% en tasa de victoria")
        else:
            diferencia = resultado_mantener['porcentaje_victorias'] - resultado_cambiar['porcentaje_victorias']
            print(f"✅ MEJOR ESTRATEGIA: MANTENER LA PUERTA")
            print(f"   Mejora del {diferencia:.2f}% en tasa de victoria")
        print(f"{'='*60}\n")
