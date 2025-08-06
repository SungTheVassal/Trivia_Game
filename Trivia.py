import tkinter as tk
from tkinter import messagebox, font
import random
import pygame

usuarios_registrados = {
    "admin": "1234",
    "player1": "python",
    "profe": "tkinter",
    "user": "test"
}

banco_de_preguntas = [
    # Tecnología y Programación
    {"pregunta": "¿Qué compañía desarrolló el sistema operativo Windows?", "opciones": ["Apple", "Linux Foundation", "Google", "Microsoft"], "respuesta_correcta": "Microsoft"},
    {"pregunta": "¿Cuál de estos no es un lenguaje de programación?", "opciones": ["Python", "Java", "HTML", "C++"], "respuesta_correcta": "HTML"},
    {"pregunta": "¿Qué significa 'CPU' en informática?", "opciones": ["Unidad de Poder Central", "Unidad Central de Procesamiento", "Cable de Poder Universal", "Circuito Primario Unificado"], "respuesta_correcta": "Unidad Central de Procesamiento"},
    {"pregunta": "¿En qué año se lanzó el primer iPhone?", "opciones": ["2005", "2007", "2010", "2001"], "respuesta_correcta": "2007"},
    {"pregunta": "La ley de Moore postula que el número de transistores en un microchip se duplica cada...", "opciones": ["Año", "Dos años", "Cinco años", "Seis meses"], "respuesta_correcta": "Dos años"},
    {"pregunta": "¿Qué es 'GitHub'?", "opciones": ["Un videojuego", "Una red social", "Una plataforma para alojar código", "Un tipo de virus"], "respuesta_correcta": "Una plataforma para alojar código"},
    {"pregunta": "¿Cuál de las siguientes empresas es conocida por sus tarjetas gráficas (GPU)?", "opciones": ["Intel", "AMD", "NVIDIA", "Qualcomm"], "respuesta_correcta": "NVIDIA"},
    {"pregunta": "En Python, ¿qué palabra clave se usa para definir una función?", "opciones": ["function", "def", "fun", "define"], "respuesta_correcta": "def"},
    {"pregunta": "¿Qué significa la 'S' en 'HTTPS'?", "opciones": ["Sistema", "Seguro", "Servidor", "Sincronizado"], "respuesta_correcta": "Seguro"},
    {"pregunta": "¿Cuál fue uno de los primeros videojuegos arcade exitosos, lanzado en 1978?", "opciones": ["Pac-Man", "Donkey Kong", "Space Invaders", "Pong"], "respuesta_correcta": "Space Invaders"},
    
    # Cultura General y Ciencia
    {"pregunta": "¿En qué popular videojuego construyes con bloques y te enfrentas a 'Creepers'?", "opciones": ["Roblox", "Fortnite", "Minecraft", "Terraria"], "respuesta_correcta": "Minecraft"},
    {"pregunta": "¿Cuál es la capital de Venezuela?", "opciones": ["Bogotá", "Caracas", "Lima", "Quito"], "respuesta_correcta": "Caracas"},
    {"pregunta": "¿Quién escribió 'Cien años de soledad'?", "opciones": ["Mario Vargas Llosa", "Julio Cortázar", "Gabriel García Márquez", "Jorge Luis Borges"], "respuesta_correcta": "Gabriel García Márquez"},
    {"pregunta": "¿Cuál es el planeta más grande de nuestro sistema solar?", "opciones": ["Tierra", "Marte", "Júpiter", "Saturno"], "respuesta_correcta": "Júpiter"},
    {"pregunta": "¿Cuál es el resultado matemático de 2 + 2 * 2?", "opciones": ["8", "6", "4", "10"], "respuesta_correcta": "6"},
    {"pregunta": "¿Qué elemento químico tiene el símbolo 'Au'?", "opciones": ["Plata", "Argón", "Oro", "Aluminio"], "respuesta_correcta": "Oro"},
    {"pregunta": "¿En qué país se encuentra la Torre Eiffel?", "opciones": ["Italia", "España", "Francia", "Alemania"], "respuesta_correcta": "Francia"},
    {"pregunta": "¿Cuál es el río más largo del mundo?", "opciones": ["Nilo", "Amazonas", "Yangtsé", "Misisipi"], "respuesta_correcta": "Amazonas"},
    {"pregunta": "¿Quién pintó la 'Mona Lisa'?", "opciones": ["Vincent van Gogh", "Pablo Picasso", "Leonardo da Vinci", "Miguel Ángel"], "respuesta_correcta": "Leonardo da Vinci"},
    {"pregunta": "¿Cuántos huesos tiene un ser humano adulto?", "opciones": ["206", "212", "198", "300"], "respuesta_correcta": "206"},
    {"pregunta": "¿Cuál es el océano más grande del mundo?", "opciones": ["Atlántico", "Índico", "Ártico", "Pacífico"], "respuesta_correcta": "Pacífico"},
    {"pregunta": "La Gran Muralla China fue construida para protegerse de...", "opciones": ["Inundaciones", "Animales salvajes", "Invasores del norte", "Vientos fuertes"], "respuesta_correcta": "Invasores del norte"},
    {"pregunta": "¿Qué gas es esencial para la respiración humana?", "opciones": ["Nitrógeno", "Dióxido de carbono", "Oxígeno", "Hidrógeno"], "respuesta_correcta": "Oxígeno"},
    {"pregunta": "¿En qué continente se encuentra Egipto?", "opciones": ["Asia", "Europa", "África", "Oceanía"], "respuesta_correcta": "África"},
    {"pregunta": "¿Cuál es la montaña más alta del mundo?", "opciones": ["K2", "Kangchenjunga", "Lhotse", "Everest"], "respuesta_correcta": "Everest"},

    # Entretenimiento y Cine
    {"pregunta": "¿Quién dirigió la película 'Pulp Fiction'?", "opciones": ["Steven Spielberg", "Martin Scorsese", "Quentin Tarantino", "James Cameron"], "respuesta_correcta": "Quentin Tarantino"},
    {"pregunta": "¿Cuál de estas bandas de rock es de origen británico?", "opciones": ["Nirvana", "The Ramones", "Queen", "Metallica"], "respuesta_correcta": "Queen"},
    {"pregunta": "En la saga 'Star Wars', ¿quién es el padre de Luke Skywalker?", "opciones": ["Obi-Wan Kenobi", "Emperador Palpatine", "Darth Vader", "Han Solo"], "respuesta_correcta": "Darth Vader"},
    {"pregunta": "¿Cuál es el nombre del protagonista principal de la saga 'Harry Potter'?", "opciones": ["Ron Weasley", "Draco Malfoy", "Harry Potter", "Severus Snape"], "respuesta_correcta": "Harry Potter"},
    {"pregunta": "La serie 'Juego de Tronos' está basada en los libros de...", "opciones": ["J.R.R. Tolkien", "George R.R. Martin", "Stephen King", "J.K. Rowling"], "respuesta_correcta": "George R.R. Martin"},
    {"pregunta": "¿Qué actor interpreta a Iron Man en el Universo Cinematográfico de Marvel?", "opciones": ["Chris Evans", "Chris Hemsworth", "Mark Ruffalo", "Robert Downey Jr."], "respuesta_correcta": "Robert Downey Jr."},
    {"pregunta": "¿Cuál de estas películas ganó el Óscar a la Mejor Película en 2020?", "opciones": ["1917", "Joker", "Parásitos", "El Irlandés"], "respuesta_correcta": "Parásitos"},
    {"pregunta": "¿Cómo se llama el martillo de Thor?", "opciones": ["Stormbreaker", "Gungnir", "Mjolnir", "Excalibur"], "respuesta_correcta": "Mjolnir"},
    {"pregunta": "Freddy Mercury fue el vocalista de la banda...", "opciones": ["The Beatles", "Led Zeppelin", "Queen", "Pink Floyd"], "respuesta_correcta": "Queen"},
    {"pregunta": "¿Cuál es el nombre del león protagonista en 'El Rey León'?", "opciones": ["Mufasa", "Scar", "Simba", "Timón"], "respuesta_correcta": "Simba"},
    
    # Deportes
    {"pregunta": "¿En qué deporte se destaca Michael Jordan?", "opciones": ["Fútbol", "Béisbol", "Baloncesto", "Tenis"], "respuesta_correcta": "Baloncesto"},
    {"pregunta": "¿Cuántos jugadores tiene un equipo de fútbol en el campo?", "opciones": ["9", "10", "11", "12"], "respuesta_correcta": "11"},
    {"pregunta": "¿Qué país ha ganado más Copas del Mundo de la FIFA?", "opciones": ["Alemania", "Argentina", "Italia", "Brasil"], "respuesta_correcta": "Brasil"},
    {"pregunta": "¿Quién es considerado el mejor nadador olímpico de todos los tiempos?", "opciones": ["Mark Spitz", "Michael Phelps", "Ian Thorpe", "Caeleb Dressel"], "respuesta_correcta": "Michael Phelps"},
    {"pregunta": "El Super Bowl es el partido final de qué liga deportiva?", "opciones": ["NBA (Baloncesto)", "MLB (Béisbol)", "NHL (Hockey)", "NFL (Fútbol Americano)"], "respuesta_correcta": "NFL (Fútbol Americano)"},
]


class TriviaApp:
    def __init__(self, root):
        self.ventana = root
        self.ventana.title("Trivialitico")
        self.ventana.geometry("600x550")
        self.ventana.resizable(False, False)
        self.ventana.configure(bg="#1a1a2e")

        try:
            pygame.mixer.init()
            self.sonido_correcto = pygame.mixer.Sound("audio/correcto.mp3")
            self.sonido_incorrecto = pygame.mixer.Sound("audio/incorrecto.mp3")
            
            pygame.mixer.music.load("audio/fondo.mp3")
            pygame.mixer.music.play(loops=-1)
            
        except pygame.error as e:
            print(f"Error de Pygame: {e}") 
            messagebox.showwarning("Error de Audio", "No se pudieron cargar todos los archivos de audio. Revisa la carpeta 'audio'.")
            self.sonido_correcto = None
            self.sonido_incorrecto = None

        self.nombre_usuario = tk.StringVar()
        self.puntaje = 0
        self.pregunta_actual_idx = 0
        self.racha = 0
        self.preguntas_juego_actual = []

        self.font_titulo = font.Font(family="Consolas", size=24, weight="bold")
        self.font_normal = font.Font(family="Consolas", size=12)
        self.font_botones = font.Font(family="Consolas", size=12, weight="bold")
        
        self.estilo_label = {"bg": "#1a1a2e", "fg": "#e94560", "font": self.font_titulo}
        self.estilo_label_normal = {"bg": "#1a1a2e", "fg": "white", "font": self.font_normal}
        self.estilo_entry = {"bg": "#16213e", "fg": "#00f5d4", "font": self.font_normal, "insertbackground": "#00f5d4", "borderwidth": 2, "relief": "flat"}
        self.estilo_boton = {"bg": "#e94560", "fg": "white", "font": self.font_botones, "borderwidth": 0, "relief": "flat", "activebackground": "#16213e", "activeforeground": "white"}
        
        self.crear_pantalla_bienvenida()

    def limpiar_pantalla(self):
        for widget in self.ventana.winfo_children():
            widget.destroy()

    def crear_pantalla_bienvenida(self):
        self.limpiar_pantalla()
        frame_login = tk.Frame(self.ventana, bg="#1a1a2e")
        frame_login.pack(pady=50, padx=20, expand=True)

        tk.Label(frame_login, text="BIENVENIDO A TRIVIALITICO", **self.estilo_label).pack(pady=(0, 30))
        
        tk.Label(frame_login, text="Usuario:", **self.estilo_label_normal).pack(anchor="w")
        entry_usuario = tk.Entry(frame_login, **self.estilo_entry, width=30)
        entry_usuario.pack(pady=5, ipady=5)

        tk.Label(frame_login, text="Contraseña:", **self.estilo_label_normal).pack(anchor="w")
        entry_contra = tk.Entry(frame_login, show="*", **self.estilo_entry, width=30)
        entry_contra.pack(pady=5, ipady=5)

        frame_botones_login = tk.Frame(frame_login, bg="#1a1a2e")
        frame_botones_login.pack(pady=15)
        
        tk.Button(frame_botones_login, text="INICIAR SESIÓN", command=lambda: self.validar_login(entry_usuario.get(), entry_contra.get()), **self.estilo_boton, width=15, height=2).pack(side="left", padx=5)
        tk.Button(frame_botones_login, text="REGISTRARSE", command=lambda: self.registrar_usuario(entry_usuario.get(), entry_contra.get()), **self.estilo_boton, width=15, height=2).pack(side="left", padx=5)
        
        tk.Button(frame_login, text="SALIR", command=self.ventana.quit, **self.estilo_boton, width=15).pack(pady=5)

        entry_usuario.focus()

    def crear_menu_principal(self):
        self.limpiar_pantalla()
        frame_menu = tk.Frame(self.ventana, bg="#1a1a2e")
        frame_menu.pack(pady=50, padx=20, expand=True)
        
        nombre_bienvenida = self.nombre_usuario.get()
        tk.Label(frame_menu, text=f"¡HOLA, {nombre_bienvenida.upper()}!", **self.estilo_label).pack(pady=(0, 40))
        
        tk.Button(frame_menu, text="🎮 INICIAR JUEGO", command=self.iniciar_juego, **self.estilo_boton, width=20, height=2).pack(pady=10)
        tk.Button(frame_menu, text="ℹ️ INSTRUCCIONES", command=self.mostrar_instrucciones, **self.estilo_boton, width=20, height=2).pack(pady=10)

    def crear_pantalla_pregunta(self):
        self.limpiar_pantalla()

        frame_pregunta = tk.Frame(self.ventana, bg="#1a1a2e")
        frame_pregunta.pack(pady=20, padx=30, fill="both", expand=True)

        pregunta_info = self.preguntas_juego_actual[self.pregunta_actual_idx]
        
        tk.Label(frame_pregunta, text=f"Pregunta {self.pregunta_actual_idx + 1}/{len(self.preguntas_juego_actual)} | Puntaje: {self.puntaje}", font=self.font_normal, bg="#1a1a2e", fg="#00f5d4").pack(pady=(0, 10))
        
        tk.Label(frame_pregunta, text=pregunta_info["pregunta"], wraplength=500, justify="center", bg="#1a1a2e", fg="white", font=("Consolas", 14, "bold")).pack(pady=(5, 15))
        
        opcion_elegida = tk.StringVar(value=None)
        
        self.botones_opciones = []
        for opcion in pregunta_info["opciones"]:
            rb = tk.Radiobutton(frame_pregunta, text=opcion, variable=opcion_elegida, value=opcion,
                                bg="#1a1a2e", fg="white", font=self.font_normal, selectcolor="#16213e",
                                activebackground="#1a1a2e", activeforeground="white", indicatoron=0,
                                relief="flat", borderwidth=2, width=40, pady=10)
            rb.pack(pady=4)
            self.botones_opciones.append(rb)
        
        self.feedback_label = tk.Label(frame_pregunta, text="", bg="#1a1a2e", font=("Consolas", 12, "bold"))
        self.feedback_label.pack(pady=10)

        self.boton_siguiente = tk.Button(frame_pregunta, text="SIGUIENTE ❯", command=lambda: self.verificar_respuesta(opcion_elegida.get()), **self.estilo_boton, width=15, height=2)
        self.boton_siguiente.pack(pady=10)

    def crear_pantalla_resultados(self):
        pygame.mixer.music.stop()
        self.limpiar_pantalla()
        
        frame_resultados = tk.Frame(self.ventana, bg="#1a1a2e")
        frame_resultados.pack(pady=50, padx=20, expand=True)

        tk.Label(frame_resultados, text="🏆 RESULTADOS FINALES 🏆", **self.estilo_label).pack(pady=(0, 30))

        mensaje_final = ""
        musica_final = ""
        if self.puntaje >= 1000:
            mensaje_final = "¡MAESTRO DE TRIVIALITICO! Tu puntaje es legendario."
            musica_final = "audio/final_maestro.mp3"
        elif self.puntaje >= 500:
            mensaje_final = "¡Excelente! Demuestras un gran conocimiento."
            musica_final = "audio/final_excelente.mp3"
        elif self.puntaje > 0:
            mensaje_final = "¡Buen intento! Sigue practicando para mejorar."
            musica_final = "audio/final_bueno.mp3"
        else:
            mensaje_final = "Parece que hoy no fue tu día. ¡Ánimo para la próxima!"
            musica_final = "audio/final_malo.mp3"
        
        try:
            pygame.mixer.music.load(musica_final)
            pygame.mixer.music.play()
        except pygame.error:
            pass

        tk.Label(frame_resultados, text=f"Puntaje Final: {self.puntaje}", font=self.font_titulo, bg="#1a1a2e", fg="#00f5d4").pack(pady=10)
        tk.Label(frame_resultados, text=mensaje_final, wraplength=400, justify="center", **self.estilo_label_normal).pack(pady=20)
        
        tk.Button(frame_resultados, text="VER CRÉDITOS ❯", command=self.crear_pantalla_creditos, **self.estilo_boton, width=20, height=2).pack(pady=20)

    def crear_pantalla_creditos(self):
        self.limpiar_pantalla()

        frame_creditos = tk.Frame(self.ventana, bg="#1a1a2e")
        frame_creditos.pack(pady=40, padx=20, expand=True)

        tk.Label(frame_creditos, text="CRÉDITOS", **self.estilo_label).pack(pady=(0, 20))
        
        tk.Label(frame_creditos, text="Trivialitico", bg="#1a1a2e", fg="white", font=("Consolas", 14, "bold")).pack()
        tk.Label(frame_creditos, text="Desarrollado por: Alexander Aguilar", **self.estilo_label_normal).pack(pady=(10,0))
        tk.Label(frame_creditos, text="", bg="#1a1a2e").pack(pady=3) 
        tk.Label(frame_creditos, text="Libreria Grafica: Tkinter", **self.estilo_label_normal).pack()
        tk.Label(frame_creditos, text="Libreria de Audio: Pygame", **self.estilo_label_normal).pack()
        tk.Label(frame_creditos, text="", bg="#1a1a2e").pack(pady=3)
        tk.Label(frame_creditos, text="Musica Utilizada de:", **self.estilo_label_normal).pack(pady=(10,0))
        tk.Label(frame_creditos, text="Balatro", **self.estilo_label_normal).pack()
        tk.Label(frame_creditos, text="Mario Kart Wii", **self.estilo_label_normal).pack()
        tk.Label(frame_creditos, text="Yu-Gi-Oh! Forbidden Memories", **self.estilo_label_normal).pack()
        tk.Label(frame_creditos, text="Final Fantasy VII", **self.estilo_label_normal).pack()
        
        tk.Button(frame_creditos, text="⟲ VOLVER AL INICIO", command=self.reiniciar_app, **self.estilo_boton, width=20, height=2).pack(pady=30)

    def validar_login(self, usuario, contra):
        if usuario in usuarios_registrados and usuarios_registrados[usuario] == contra:
            self.nombre_usuario.set(usuario)
            self.crear_menu_principal()
        else:
            messagebox.showerror("Error de Acceso", "Usuario o contraseña incorrectos.")

    def registrar_usuario(self, usuario, contra):
        if not usuario or not contra:
            messagebox.showerror("Error de Registro", "El nombre de usuario y la contraseña no pueden estar vacíos.")
            return
        if usuario in usuarios_registrados:
            messagebox.showerror("Error de Registro", f"El nombre de usuario '{usuario}' ya existe. Por favor, elige otro.")
            return
        
        usuarios_registrados[usuario] = contra
        messagebox.showinfo("Registro Exitoso", f"¡Usuario '{usuario}' registrado con éxito! Ahora puedes iniciar sesión.")

    def iniciar_juego(self):
        self.puntaje = 0
        self.pregunta_actual_idx = 0
        self.racha = 0
        self.preguntas_juego_actual = random.sample(banco_de_preguntas, 10)
        self.crear_pantalla_pregunta()

    def verificar_respuesta(self, respuesta_seleccionada):
        if not respuesta_seleccionada:
            messagebox.showwarning("Sin respuesta", "Por favor, selecciona una opción.")
            return

        for boton in self.botones_opciones:
            boton.config(state="disabled")
        self.boton_siguiente.config(state="disabled")

        respuesta_correcta = self.preguntas_juego_actual[self.pregunta_actual_idx]["respuesta_correcta"]
        
        if respuesta_seleccionada == respuesta_correcta:
            if self.sonido_correcto: self.sonido_correcto.play()
            puntos_ganados = 100 + (self.racha * 20)
            self.puntaje += puntos_ganados
            self.racha += 1
            self.feedback_label.config(text=f"¡CORRECTO! +{puntos_ganados} Puntos", fg="green")
        else:
            if self.sonido_incorrecto: self.sonido_incorrecto.play()
            self.puntaje -= 50
            self.racha = 0
            self.feedback_label.config(text=f"INCORRECTO. -50 Puntos", fg="red")
        
        self.ventana.after(2000, self.siguiente_pregunta)

    def siguiente_pregunta(self):
        self.pregunta_actual_idx += 1
        if self.pregunta_actual_idx < len(self.preguntas_juego_actual):
            self.crear_pantalla_pregunta()
        else:
            self.crear_pantalla_resultados()
            
    def reiniciar_app(self):
        pygame.mixer.music.stop()
        try:
            pygame.mixer.music.load("audio/fondo.mp3")
            pygame.mixer.music.play(loops=-1)
        except pygame.error:
            pass
        self.crear_pantalla_bienvenida()

    def mostrar_instrucciones(self):
        instrucciones = """
        INSTRUCCIONES DE TRIVIALITICO ℹ️

        1. Se te presentarán 10 preguntas aleatorias.
        2. Selecciona una opción y haz clic en 'SIGUIENTE'.
        
        PUNTUACIÓN:
        - Respuesta Correcta: +100 Puntos
        - Respuesta Incorrecta: -50 Puntos
        - Racha: Por cada respuesta correcta consecutiva, ganas +20 puntos adicionales (120, 140, 160...). La racha se rompe si fallas.

        ¡Demuestra tu conocimiento y consigue el puntaje más alto!
        """
        messagebox.showinfo("Instrucciones", instrucciones)

if __name__ == "__main__":
    ventana_principal = tk.Tk()
    app = TriviaApp(ventana_principal)
    ventana_principal.mainloop()