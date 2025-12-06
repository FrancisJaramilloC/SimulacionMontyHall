# 🚪 Simulación del Problema de Monty Hall

Programa en Python para simular el famoso problema de Monty Hall con 3 puertas, donde el premio es una deliciosa salchipapa 🍟.

## 📋 Descripción

Este proyecto implementa una simulación modular del problema de Monty Hall, permitiendo tanto jugar de forma interactiva como realizar simulaciones masivas para demostrar estadísticamente cuál estrategia es mejor (cambiar o mantener la puerta inicial).

## 🎮 Características

- **Modo Interactivo**: Juega manualmente y toma decisiones en tiempo real
- **Modo Simulación**: Ejecuta miles de simulaciones para comparar estrategias
- **Diseño Modular**: Arquitectura extensible para futuras implementaciones (ej: cartas)
- **Interfaz Amigable**: Menú intuitivo con emojis y mensajes claros

## 📁 Estructura del Proyecto

```
SimulacionMontyHall/
│
├── gui.py            # ⭐ Interfaz gráfica (Tkinter) - RECOMENDADO
├── main.py           # Programa de consola con menús interactivos
├── monty_hall.py     # Lógica del juego (clase JuegoMontyHall)
├── puerta.py         # Clase Puerta para representar cada puerta
├── simulador.py      # Simulador para ejecutar múltiples partidas
└── README.md         # Este archivo
```

## 🚀 Cómo Usar

### Interfaz Gráfica (Recomendado):

```bash
python gui.py
```

Características de la GUI:
- 🎨 Interfaz visual moderna y atractiva
- 🖱️ Interacción con clic de ratón
- 📊 Estadísticas en tiempo real
- 🔄 Simulaciones integradas
- 💡 Mensajes visuales intuitivos

### Interfaz de Consola:

```bash
python main.py
```

Opciones del menú:
1. **Jugar una partida interactiva**: Experimenta el problema tú mismo
2. **Ejecutar simulación**: Compara las estrategias con estadísticas
3. **Salir**: Termina el programa

## 🎯 El Problema de Monty Hall

El problema consiste en:

1. Tienes 3 puertas: una tiene una salchipapa 🍟 (premio), las otras dos están vacías
2. Eliges una puerta
3. Monty Hall (el presentador) abre una de las puertas que NO elegiste y que está vacía
4. Ahora tienes la opción de **cambiar** tu elección o **mantenerla**
5. ¿Qué estrategia es mejor?

### 📊 Resultados Esperados

- **Mantener la puerta inicial**: ~33.33% de probabilidad de ganar
- **Cambiar de puerta**: ~66.67% de probabilidad de ganar

## 🛠️ Arquitectura Modular

El proyecto está diseñado pensando en extensibilidad:

- **`Puerta`**: Clase base que puede ser extendida para otros elementos (cartas, cajas, etc.)
- **`JuegoMontyHall`**: Lógica del juego independiente de la interfaz
- **`SimuladorMontyHall`**: Motor de simulaciones reutilizable
- **`main.py`**: Interfaz de usuario separada de la lógica

## 🔮 Futuras Extensiones

- [ ] Implementar versión con cartas
- [ ] Aumentar número de puertas (4, 5, n puertas)
- [ ] Gráficos de resultados con matplotlib
- [ ] Exportar estadísticas a CSV
- [ ] GUI con tkinter o PyQt

## 📝 Requisitos

- Python 3.6 o superior
- No requiere librerías externas (solo módulos estándar)

## 👨‍💻 Autor

Francisco Jaramillo C.

## 📄 Licencia

Este proyecto es de código abierto y está disponible para uso educativo.