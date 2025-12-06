"""
Módulo para representar una puerta en el juego de Monty Hall.
Este diseño permite futuras extensiones con otros elementos (como cartas).
"""

class Puerta:
    """
    Representa una puerta en el problema de Monty Hall.
    """
    
    def __init__(self, numero: int, tiene_premio: bool = False):
        """
        Inicializa una puerta.
        
        Args:
            numero: Número identificador de la puerta (1, 2, 3, etc.)
            tiene_premio: True si la puerta tiene el premio (salchipapa), False si no
        """
        self.numero = numero
        self.tiene_premio = tiene_premio
        self.revelada = False
        
    def revelar(self) -> bool:
        """
        Revela el contenido de la puerta.
        
        Returns:
            True si tiene premio, False si no
        """
        self.revelada = True
        return self.tiene_premio
    
    def __str__(self) -> str:
        """Representación en string de la puerta."""
        if self.revelada:
            contenido = "🍟 SALCHIPAPA" if self.tiene_premio else "❌ Vacía"
            return f"Puerta {self.numero}: {contenido}"
        return f"Puerta {self.numero}: 🚪 Cerrada"
    
    def __repr__(self) -> str:
        """Representación para debugging."""
        return f"Puerta(numero={self.numero}, tiene_premio={self.tiene_premio}, revelada={self.revelada})"
