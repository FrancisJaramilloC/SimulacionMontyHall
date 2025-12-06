"""
Módulo principal del juego Monty Hall.
Contiene la lógica del juego con puertas.
"""

import random
from typing import List, Optional
from puerta import Puerta


class JuegoMontyHall:
    """
    Implementa la lógica del problema de Monty Hall con puertas.
    """
    
    def __init__(self, num_puertas: int = 3):
        """
        Inicializa el juego con el número de puertas especificado.
        
        Args:
            num_puertas: Número total de puertas (por defecto 3)
        """
        self.num_puertas = num_puertas
        self.puertas: List[Puerta] = []
        self.puerta_premio: Optional[int] = None
        self.puerta_seleccionada: Optional[int] = None
        self.puerta_revelada: Optional[int] = None
        self._inicializar_juego()
    
    def _inicializar_juego(self):
        """Inicializa las puertas y coloca el premio aleatoriamente."""
        # Crear las puertas
        self.puertas = [Puerta(i) for i in range(1, self.num_puertas + 1)]
        
        # Colocar el premio (salchipapa) en una puerta aleatoria
        self.puerta_premio = random.randint(1, self.num_puertas)
        self.puertas[self.puerta_premio - 1].tiene_premio = True
    
    def seleccionar_puerta(self, numero_puerta: int) -> bool:
        """
        El jugador selecciona una puerta.
        
        Args:
            numero_puerta: Número de la puerta seleccionada
            
        Returns:
            True si la selección es válida, False si no
        """
        if 1 <= numero_puerta <= self.num_puertas:
            self.puerta_seleccionada = numero_puerta
            return True
        return False
    
    def revelar_puerta_vacia(self) -> int:
        """
        Monty Hall revela una puerta vacía (sin premio) que no fue seleccionada.
        
        Returns:
            Número de la puerta revelada
        """
        # Obtener puertas que no fueron seleccionadas y no tienen premio
        puertas_disponibles = [
            p.numero for p in self.puertas 
            if p.numero != self.puerta_seleccionada and not p.tiene_premio
        ]
        
        # Seleccionar una aleatoriamente
        self.puerta_revelada = random.choice(puertas_disponibles)
        self.puertas[self.puerta_revelada - 1].revelar()
        
        return self.puerta_revelada
    
    def cambiar_seleccion(self) -> int:
        """
        Cambia la selección a la otra puerta disponible.
        
        Returns:
            Número de la nueva puerta seleccionada
        """
        # Encontrar la puerta que no está seleccionada ni revelada
        for puerta in self.puertas:
            if puerta.numero != self.puerta_seleccionada and puerta.numero != self.puerta_revelada:
                self.puerta_seleccionada = puerta.numero
                return self.puerta_seleccionada
        
        return self.puerta_seleccionada
    
    def abrir_puerta_final(self) -> bool:
        """
        Abre la puerta seleccionada y determina si el jugador ganó.
        
        Returns:
            True si ganó (tiene el premio), False si perdió
        """
        puerta_final = self.puertas[self.puerta_seleccionada - 1]
        puerta_final.revelar()
        return puerta_final.tiene_premio
    
    def obtener_puertas_cerradas(self) -> List[int]:
        """
        Obtiene la lista de puertas que aún están cerradas.
        
        Returns:
            Lista con los números de las puertas cerradas
        """
        return [p.numero for p in self.puertas if not p.revelada]
    
    def mostrar_estado(self):
        """Muestra el estado actual de todas las puertas."""
        for puerta in self.puertas:
            print(puerta)
    
    def reiniciar(self):
        """Reinicia el juego para una nueva partida."""
        self.puertas = []
        self.puerta_premio = None
        self.puerta_seleccionada = None
        self.puerta_revelada = None
        self._inicializar_juego()
