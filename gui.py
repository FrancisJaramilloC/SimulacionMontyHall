"""
Interfaz gráfica para el problema de Monty Hall usando Tkinter.
"""

import tkinter as tk
from tkinter import ttk, messagebox
from monty_hall import JuegoMontyHall
from simulador import SimuladorMontyHall
import random


class MontyHallGUI:
    """Interfaz gráfica principal para el juego de Monty Hall."""
    
    def __init__(self, root):
        self.root = root
        self.root.title("🚪 Problema de Monty Hall - Simulación")
        self.root.geometry("800x600")
        self.root.configure(bg="#2C3E50")
        
        # Variables del juego
        self.juego = None
        self.fase = "inicial"  # inicial, revelada, final
        self.botones_puertas = []
        
        # Configurar estilo
        self.configurar_estilo()
        
        # Crear interfaz
        self.crear_interfaz()
        
        # Centrar ventana
        self.centrar_ventana()
    
    def configurar_estilo(self):
        """Configura los estilos de los widgets."""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Estilo para botones
        style.configure('Puerta.TButton',
                       font=('Arial', 14, 'bold'),
                       padding=20,
                       background='#3498DB',
                       foreground='white')
        
        style.map('Puerta.TButton',
                 background=[('active', '#2980B9'), ('disabled', '#95A5A6')])
        
        # Estilo para botón de acción
        style.configure('Accion.TButton',
                       font=('Arial', 12, 'bold'),
                       padding=10,
                       background='#27AE60',
                       foreground='white')
        
        style.map('Accion.TButton',
                 background=[('active', '#229954')])
    
    def crear_interfaz(self):
        """Crea todos los elementos de la interfaz."""
        # Frame principal
        main_frame = tk.Frame(self.root, bg="#2C3E50")
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Título
        titulo = tk.Label(main_frame,
                         text="🎮 PROBLEMA DE MONTY HALL 🎮",
                         font=("Arial", 24, "bold"),
                         bg="#2C3E50",
                         fg="#ECF0F1")
        titulo.pack(pady=(0, 10))
        
        # Subtítulo con instrucciones
        self.label_instrucciones = tk.Label(main_frame,
                                           text="¡Encuentra la SALCHIPAPA 🍟 detrás de una de las 3 puertas!",
                                           font=("Arial", 12),
                                           bg="#2C3E50",
                                           fg="#BDC3C7",
                                           wraplength=700)
        self.label_instrucciones.pack(pady=(0, 20))
        
        # Frame para las puertas
        self.puertas_frame = tk.Frame(main_frame, bg="#2C3E50")
        self.puertas_frame.pack(pady=20)
        
        # Frame para mensajes
        self.mensaje_frame = tk.Frame(main_frame, bg="#34495E", relief=tk.RAISED, bd=2)
        self.mensaje_frame.pack(pady=20, fill=tk.X, padx=50)
        
        self.label_mensaje = tk.Label(self.mensaje_frame,
                                      text="Haz clic en 'Nuevo Juego' para comenzar",
                                      font=("Arial", 11, "bold"),
                                      bg="#34495E",
                                      fg="#F39C12",
                                      wraplength=650,
                                      pady=10)
        self.label_mensaje.pack()
        
        # Frame para botones de acción
        botones_frame = tk.Frame(main_frame, bg="#2C3E50")
        botones_frame.pack(pady=10)
        
        self.btn_nuevo_juego = ttk.Button(botones_frame,
                                          text="🎲 Nuevo Juego",
                                          style='Accion.TButton',
                                          command=self.nuevo_juego)
        self.btn_nuevo_juego.grid(row=0, column=0, padx=5)
        
        self.btn_cambiar = ttk.Button(botones_frame,
                                      text="🔄 Cambiar de Puerta",
                                      style='Accion.TButton',
                                      command=self.cambiar_puerta,
                                      state='disabled')
        self.btn_cambiar.grid(row=0, column=1, padx=5)
        
        self.btn_mantener = ttk.Button(botones_frame,
                                       text="📌 Mantener Selección",
                                       style='Accion.TButton',
                                       command=self.mantener_seleccion,
                                       state='disabled')
        self.btn_mantener.grid(row=0, column=2, padx=5)
        
        self.btn_simulacion = ttk.Button(botones_frame,
                                        text="📊 Ver Simulación",
                                        style='Accion.TButton',
                                        command=self.abrir_simulacion)
        self.btn_simulacion.grid(row=0, column=3, padx=5)
        
        # Estadísticas
        self.stats_frame = tk.Frame(main_frame, bg="#2C3E50")
        self.stats_frame.pack(pady=10)
        
        self.victorias = 0
        self.derrotas = 0
        
        self.label_stats = tk.Label(self.stats_frame,
                                    text="📈 Estadísticas - Victorias: 0 | Derrotas: 0 | Tasa: 0.0%",
                                    font=("Arial", 11),
                                    bg="#2C3E50",
                                    fg="#1ABC9C")
        self.label_stats.pack()
    
    def crear_puertas(self):
        """Crea los botones de las puertas."""
        # Limpiar puertas anteriores
        for widget in self.puertas_frame.winfo_children():
            widget.destroy()
        self.botones_puertas.clear()
        
        # Crear 3 puertas
        for i in range(1, 4):
            btn = tk.Button(self.puertas_frame,
                          text=f"🚪\nPuerta {i}",
                          font=("Arial", 16, "bold"),
                          width=12,
                          height=6,
                          bg="#3498DB",
                          fg="white",
                          activebackground="#2980B9",
                          activeforeground="white",
                          relief=tk.RAISED,
                          bd=3,
                          cursor="hand2",
                          command=lambda num=i: self.seleccionar_puerta(num))
            btn.grid(row=0, column=i-1, padx=15)
            self.botones_puertas.append(btn)
    
    def nuevo_juego(self):
        """Inicia un nuevo juego."""
        self.juego = JuegoMontyHall(num_puertas=3)
        self.fase = "inicial"
        self.crear_puertas()
        
        self.label_instrucciones.config(text="Selecciona una puerta haciendo clic en ella")
        self.label_mensaje.config(text="🤔 ¿Detrás de qué puerta estará la SALCHIPAPA? 🍟", fg="#F39C12")
        
        # Habilitar/deshabilitar botones
        self.btn_cambiar.config(state='disabled')
        self.btn_mantener.config(state='disabled')
        
        # Habilitar todas las puertas
        for btn in self.botones_puertas:
            btn.config(state='normal', bg="#3498DB")
    
    def seleccionar_puerta(self, numero):
        """Maneja la selección de una puerta."""
        if self.fase == "inicial":
            # Primera selección
            self.juego.seleccionar_puerta(numero)
            
            # Resaltar puerta seleccionada
            self.botones_puertas[numero-1].config(bg="#E67E22", text=f"🚪\nPuerta {numero}\n⭐ ELEGIDA")
            
            # Monty revela una puerta
            puerta_revelada = self.juego.revelar_puerta_vacia()
            self.botones_puertas[puerta_revelada-1].config(
                text=f"❌\nPuerta {puerta_revelada}\nVACÍA",
                bg="#E74C3C",
                state='disabled'
            )
            
            self.fase = "revelada"
            self.label_mensaje.config(
                text=f"🎭 Monty Hall revela la puerta {puerta_revelada} (vacía). ¿Quieres cambiar tu elección?",
                fg="#E74C3C"
            )
            
            # Habilitar botones de decisión
            self.btn_cambiar.config(state='normal')
            self.btn_mantener.config(state='normal')
            
            # Deshabilitar todas las puertas temporalmente
            for btn in self.botones_puertas:
                btn.config(state='disabled')
    
    def cambiar_puerta(self):
        """Cambia la selección a la otra puerta disponible."""
        if self.fase == "revelada":
            puerta_anterior = self.juego.puerta_seleccionada
            nueva_puerta = self.juego.cambiar_seleccion()
            
            # Actualizar visualización
            self.botones_puertas[puerta_anterior-1].config(bg="#3498DB", text=f"🚪\nPuerta {puerta_anterior}")
            self.botones_puertas[nueva_puerta-1].config(bg="#E67E22", text=f"🚪\nPuerta {nueva_puerta}\n⭐ ELEGIDA")
            
            self.label_mensaje.config(text=f"🔄 Has cambiado a la puerta {nueva_puerta}. Abriendo...", fg="#F39C12")
            
            # Revelar resultado después de un momento
            self.root.after(1500, self.revelar_resultado)
            
            # Deshabilitar botones
            self.btn_cambiar.config(state='disabled')
            self.btn_mantener.config(state='disabled')
    
    def mantener_seleccion(self):
        """Mantiene la selección actual."""
        if self.fase == "revelada":
            self.label_mensaje.config(
                text=f"📌 Mantienes la puerta {self.juego.puerta_seleccionada}. Abriendo...",
                fg="#F39C12"
            )
            
            # Revelar resultado después de un momento
            self.root.after(1500, self.revelar_resultado)
            
            # Deshabilitar botones
            self.btn_cambiar.config(state='disabled')
            self.btn_mantener.config(state='disabled')
    
    def revelar_resultado(self):
        """Revela el resultado final del juego."""
        gano = self.juego.abrir_puerta_final()
        self.fase = "final"
        
        # Revelar todas las puertas
        for i, puerta in enumerate(self.juego.puertas):
            if puerta.tiene_premio:
                self.botones_puertas[i].config(
                    text=f"🍟\nPuerta {puerta.numero}\nSALCHIPAPA",
                    bg="#27AE60",
                    state='disabled'
                )
            elif not puerta.revelada:
                self.botones_puertas[i].config(
                    text=f"❌\nPuerta {puerta.numero}\nVACÍA",
                    bg="#95A5A6",
                    state='disabled'
                )
        
        # Actualizar estadísticas
        if gano:
            self.victorias += 1
            self.label_mensaje.config(
                text="🎉🎊 ¡FELICIDADES! ¡GANASTE LA SALCHIPAPA! 🍟🎊🎉",
                fg="#27AE60"
            )
        else:
            self.derrotas += 1
            self.label_mensaje.config(
                text="😢 Lo siento, no ganaste esta vez. ¡Intenta de nuevo!",
                fg="#E74C3C"
            )
        
        self.actualizar_estadisticas()
        self.label_instrucciones.config(text="Haz clic en 'Nuevo Juego' para jugar otra vez")
    
    def actualizar_estadisticas(self):
        """Actualiza el display de estadísticas."""
        total = self.victorias + self.derrotas
        tasa = (self.victorias / total * 100) if total > 0 else 0
        self.label_stats.config(
            text=f"📈 Estadísticas - Victorias: {self.victorias} | Derrotas: {self.derrotas} | Tasa: {tasa:.1f}%"
        )
    
    def abrir_simulacion(self):
        """Abre una ventana con la simulación de estrategias."""
        ventana_sim = tk.Toplevel(self.root)
        ventana_sim.title("📊 Simulación de Estrategias")
        ventana_sim.geometry("600x500")
        ventana_sim.configure(bg="#2C3E50")
        
        # Título
        titulo = tk.Label(ventana_sim,
                         text="📊 SIMULACIÓN DE ESTRATEGIAS",
                         font=("Arial", 18, "bold"),
                         bg="#2C3E50",
                         fg="#ECF0F1")
        titulo.pack(pady=20)
        
        # Frame para input
        input_frame = tk.Frame(ventana_sim, bg="#2C3E50")
        input_frame.pack(pady=10)
        
        tk.Label(input_frame,
                text="Número de simulaciones:",
                font=("Arial", 11),
                bg="#2C3E50",
                fg="#ECF0F1").grid(row=0, column=0, padx=5)
        
        entry_simulaciones = tk.Entry(input_frame, font=("Arial", 11), width=15)
        entry_simulaciones.insert(0, "10000")
        entry_simulaciones.grid(row=0, column=1, padx=5)
        
        # Botón para ejecutar (antes del área de resultados para que sea visible)
        btn_ejecutar = ttk.Button(ventana_sim,
                                  text="▶️ Ejecutar Simulación",
                                  style='Accion.TButton',
                                  command=lambda: ejecutar_simulacion())
        btn_ejecutar.pack(pady=10)
        
        # Text widget para resultados
        resultado_frame = tk.Frame(ventana_sim, bg="#2C3E50")
        resultado_frame.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)
        
        # Scrollbar
        scrollbar = tk.Scrollbar(resultado_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        texto_resultados = tk.Text(resultado_frame,
                                   font=("Courier New", 10),
                                   bg="#34495E",
                                   fg="#ECF0F1",
                                   wrap=tk.WORD,
                                   relief=tk.SUNKEN,
                                   bd=2,
                                   yscrollcommand=scrollbar.set)
        texto_resultados.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=texto_resultados.yview)
        
        def ejecutar_simulacion():
            try:
                num_sims = int(entry_simulaciones.get())
                if num_sims <= 0:
                    messagebox.showerror("Error", "Ingresa un número mayor a 0")
                    return
                
                texto_resultados.delete(1.0, tk.END)
                texto_resultados.insert(tk.END, "Ejecutando simulación...\n\n")
                ventana_sim.update()
                
                simulador = SimuladorMontyHall(num_puertas=3)
                
                # Simular manteniendo
                resultado_mantener = simulador.simular(num_sims, cambiar_puerta=False)
                
                # Simular cambiando
                resultado_cambiar = simulador.simular(num_sims, cambiar_puerta=True)
                
                # Mostrar resultados
                texto_resultados.delete(1.0, tk.END)
                texto_resultados.insert(tk.END, f"{'='*60}\n")
                texto_resultados.insert(tk.END, f"SIMULACIÓN DEL PROBLEMA DE MONTY HALL\n")
                texto_resultados.insert(tk.END, f"{'='*60}\n\n")
                texto_resultados.insert(tk.END, f"Simulaciones: {num_sims:,}\n\n")
                
                texto_resultados.insert(tk.END, "📌 ESTRATEGIA: MANTENER LA PUERTA\n")
                texto_resultados.insert(tk.END, f"   Victorias: {resultado_mantener['victorias']:,}\n")
                texto_resultados.insert(tk.END, f"   Derrotas:  {resultado_mantener['derrotas']:,}\n")
                texto_resultados.insert(tk.END, f"   Tasa:      {resultado_mantener['porcentaje_victorias']:.2f}%\n\n")
                
                texto_resultados.insert(tk.END, "🔄 ESTRATEGIA: CAMBIAR DE PUERTA\n")
                texto_resultados.insert(tk.END, f"   Victorias: {resultado_cambiar['victorias']:,}\n")
                texto_resultados.insert(tk.END, f"   Derrotas:  {resultado_cambiar['derrotas']:,}\n")
                texto_resultados.insert(tk.END, f"   Tasa:      {resultado_cambiar['porcentaje_victorias']:.2f}%\n\n")
                
                texto_resultados.insert(tk.END, f"{'='*60}\n")
                if resultado_cambiar['porcentaje_victorias'] > resultado_mantener['porcentaje_victorias']:
                    diferencia = resultado_cambiar['porcentaje_victorias'] - resultado_mantener['porcentaje_victorias']
                    texto_resultados.insert(tk.END, f"✅ MEJOR ESTRATEGIA: CAMBIAR DE PUERTA\n")
                    texto_resultados.insert(tk.END, f"   Mejora del {diferencia:.2f}%\n")
                
                texto_resultados.insert(tk.END, f"{'='*60}\n")
                
            except ValueError:
                messagebox.showerror("Error", "Por favor ingresa un número válido")
    
    def centrar_ventana(self):
        """Centra la ventana en la pantalla."""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')


def main():
    """Función principal para ejecutar la aplicación."""
    root = tk.Tk()
    app = MontyHallGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
