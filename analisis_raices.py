import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import math
from datetime import datetime

class BuscadorRaices:
    def __init__(self, root):
        self.root = root
        self.root.title("Buscador de Raices - Metodos Numericos")
        self.root.geometry("1000x800")
        self.root.configure(bg='white')
        
        # Variables
        self.metodo_var = tk.StringVar()
        self.funcion_var = tk.StringVar(value="")
        self.a_var = tk.StringVar(value="")
        self.b_var = tk.StringVar(value="")
        self.x0_var = tk.StringVar(value="")
        self.x1_var = tk.StringVar(value="")
        self.x2_var = tk.StringVar(value="")
        self.tolerancia_var = tk.StringVar(value="0.01")
        self.max_iter_var = tk.StringVar(value="100")
        
        # Variables para widgets dinamicos
        self.metodo_titulo_label = None
        self.params_container = None
        
        self.crear_interfaz()
    
    def crear_interfaz(self):
        # Frame principal
        main_frame = tk.Frame(self.root, bg='white')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Titulo
        titulo = tk.Label(main_frame, text="METODOS NUMERICOS PARA ENCONTRAR RAICES", 
                         font=('Arial', 16, 'bold'), bg='white', fg='#2c3e50')
        titulo.pack(pady=(0, 20))
        
        # Frame de entrada (dos columnas)
        input_frame = tk.Frame(main_frame, bg='white', relief=tk.RAISED, bd=1)
        input_frame.pack(fill=tk.X, pady=10)
        
        # Columna izquierda
        left_frame = tk.Frame(input_frame, bg='white')
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        # Seleccion de metodo
        tk.Label(left_frame, text="Metodo:", font=('Arial', 10, 'bold'), 
                bg='white', fg='#2c3e50').pack(anchor=tk.W, pady=(0,5))
        
        metodos = ["Biseccion", "Regula Falsi", "Secante", "Punto Fijo", "Newton-Raphson", "Muller"]
        self.metodo_combo = ttk.Combobox(left_frame, textvariable=self.metodo_var, 
                                         values=metodos, width=40, font=('Arial', 10))
        self.metodo_combo.pack(anchor=tk.W, pady=(0,15))
        self.metodo_combo.bind('<<ComboboxSelected>>', self.cambiar_campos)
        
        # Funcion
        tk.Label(left_frame, text="f(x) =", font=('Arial', 10, 'bold'), 
                bg='white', fg='#2c3e50').pack(anchor=tk.W, pady=(0,5))
        
        # Frame para entrada de funcion
        func_frame = tk.Frame(left_frame, bg='white')
        func_frame.pack(anchor=tk.W, fill=tk.X, pady=(0,15))
        
        self.func_entry = tk.Entry(func_frame, textvariable=self.funcion_var, width=50, 
                                   font=('Consolas', 10), relief=tk.SOLID, bd=1)
        self.func_entry.pack(side=tk.LEFT, padx=(0,10))
        
        # Boton de ejemplo para ayudar al usuario
        btn_ejemplo = tk.Button(func_frame, text="Ejemplo", command=self.mostrar_ejemplo,
                               bg='#ecf0f1', fg='#2c3e50', font=('Arial', 9),
                               relief=tk.RAISED, bd=1, cursor='hand2')
        btn_ejemplo.pack(side=tk.LEFT)
        
        # Parametros comunes
        common_frame = tk.Frame(left_frame, bg='white')
        common_frame.pack(anchor=tk.W, fill=tk.X, pady=(0,10))
        
        tk.Label(common_frame, text="Tolerancia:", font=('Arial', 10, 'bold'), 
                bg='white', fg='#2c3e50').pack(side=tk.LEFT, padx=(0,5))
        tol_entry = tk.Entry(common_frame, textvariable=self.tolerancia_var, width=15, 
                            font=('Consolas', 10), relief=tk.SOLID, bd=1)
        tol_entry.pack(side=tk.LEFT, padx=(0,15))
        
        tk.Label(common_frame, text="Max Iteraciones:", font=('Arial', 10, 'bold'), 
                bg='white', fg='#2c3e50').pack(side=tk.LEFT, padx=(0,5))
        iter_entry = tk.Entry(common_frame, textvariable=self.max_iter_var, width=10, 
                             font=('Consolas', 10), relief=tk.SOLID, bd=1)
        iter_entry.pack(side=tk.LEFT)
        
        # Columna derecha - Parametros dinamicos
        self.right_frame = tk.Frame(input_frame, bg='white', relief=tk.SUNKEN, bd=1)
        self.right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        # Contenedor para parametros del metodo
        self.params_container = tk.Frame(self.right_frame, bg='white')
        self.params_container.pack(fill=tk.BOTH, expand=True)
        
        # Inicializar con un metodo por defecto
        self.metodo_var.set("Biseccion")
        self.cambiar_campos()
        
        # Boton Calcular
        self.btn_calcular = tk.Button(main_frame, text="CALCULAR RAIZ", 
                                     command=self.calcular_raiz,
                                     bg='#3498db', fg='white', font=('Arial', 11, 'bold'),
                                     relief=tk.RAISED, bd=2, padx=20, pady=8,
                                     cursor='hand2')
        self.btn_calcular.pack(pady=20)
        
        # Frame de resultados con tabs
        result_frame = tk.LabelFrame(main_frame, text="Resultados", 
                                    font=('Arial', 11, 'bold'), bg='white', fg='#2c3e50',
                                    relief=tk.RIDGE, bd=2)
        result_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # Notebook para tabs
        style = ttk.Style()
        style.configure('TNotebook', background='white')
        style.configure('TNotebook.Tab', background='#ecf0f1', padding=[10, 5], font=('Arial', 10))
        style.map('TNotebook.Tab', background=[('selected', '#3498db'), ('active', '#85c1e9')])
        
        self.notebook = ttk.Notebook(result_frame)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Tab de procedimiento
        self.proc_frame = tk.Frame(self.notebook, bg='white')
        self.notebook.add(self.proc_frame, text="Procedimiento Detallado")
        
        self.text_resultado = scrolledtext.ScrolledText(self.proc_frame, width=110, height=30, 
                                                        font=('Consolas', 9), 
                                                        wrap=tk.WORD,
                                                        bg='white',
                                                        fg='#2c3e50',
                                                        relief=tk.FLAT,
                                                        bd=0)
        self.text_resultado.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Configurar tags para colorear texto
        self.text_resultado.tag_config("header", foreground="#2c3e50", font=('Consolas', 11, 'bold'))
        self.text_resultado.tag_config("success", foreground="#27ae60", font=('Consolas', 10, 'bold'))
        self.text_resultado.tag_config("error", foreground="#e74c3c", font=('Consolas', 10, 'bold'))
        self.text_resultado.tag_config("info", foreground="#3498db")
        self.text_resultado.tag_config("iteration", foreground="#7f8c8d")
        self.text_resultado.tag_config("step", foreground="#555555", font=('Consolas', 9, 'italic'))
        
        # Tab de resumen
        self.summary_frame = tk.Frame(self.notebook, bg='white')
        self.notebook.add(self.summary_frame, text="Resumen")
        
        self.summary_text = scrolledtext.ScrolledText(self.summary_frame, width=110, height=30,
                                                      font=('Consolas', 10), wrap=tk.WORD,
                                                      bg='white', fg='#2c3e50')
        self.summary_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Tab de ayuda
        help_frame = tk.Frame(self.notebook, bg='white')
        self.notebook.add(help_frame, text="Ayuda")
        
        help_content = """
================================================================================
                               GUIA RAPIDA DE METODOS
================================================================================

1. BISECCION
   Formula: c = (a + b) / 2
   Requisito: f(a) * f(b) < 0 (cambio de signo)
   Convergencia: Lineal (lenta pero segura)
   Ventaja: Siempre converge si hay cambio de signo
   Desventaja: Lenta comparada con otros metodos
   
2. REGULA FALSI (Falsa Posicion)
   Formula: c = b - f(b)*(b - a)/(f(b)-f(a))
   Requisito: f(a) * f(b) < 0
   Convergencia: Superlineal
   Ventaja: Mas rapida que biseccion
   Desventaja: Puede estancarse en funciones concavas
   
3. SECANTE
   Formula: x2 = x1 - f(x1)*(x1 - x0)/(f(x1)-f(x0))
   Requisito: Dos puntos iniciales x0, x1
   Convergencia: Superlineal (orden 1.618)
   Ventaja: No requiere derivada
   Desventaja: Puede no converger si los puntos estan lejos
   
4. NEWTON-RAPHSON
   Formula: x1 = x0 - f(x0)/f'(x0)
   Requisito: Un punto inicial x0, f'(x0) != 0
   Convergencia: Cuadratica (muy rapida)
   Ventaja: Convergencia mas rapida
   Desventaja: Requiere derivada (calculada automaticamente)
   
5. PUNTO FIJO
   Formula: x1 = g(x0) donde x = g(x)
   Requisito: Funcion g(x) tal que x = g(x)
   Convergencia: Lineal si |g'(x)| < 1
   Ventaja: Simple de implementar
   Desventaja: No siempre converge
   
6. MULLER
   Formula: Parabola por 3 puntos, encuentra raiz cuadratica
   Requisito: Tres puntos iniciales x0, x1, x2
   Convergencia: Casi cuadratica (orden ~1.84)
   Ventaja: Puede encontrar raices complejas
   Desventaja: Mas complejo numericamente

================================================================================
                            SINTAXIS DE FUNCIONES
================================================================================

Operaciones basicas:
   +    suma                ej: x + 2
   -    resta               ej: x - 3
   *    multiplicacion      ej: 2*x
   /    division            ej: x/2
   **   potencia            ej: x**2

Funciones matematicas (usar math.):
   math.sin(x)      - Seno
   math.cos(x)      - Coseno
   math.tan(x)      - Tangente
   math.exp(x)      - Exponencial
   math.log(x)      - Logaritmo natural
   math.log10(x)    - Logaritmo base 10
   math.sqrt(x)     - Raiz cuadrada
   math.pi          - Constante pi (3.14159...)
   math.e           - Constante e (2.71828...)

================================================================================
                                EJEMPLOS PRACTICOS
================================================================================

Ejemplos de funciones comunes.

Funcion: x**2 - 4
   Raices: 2 y -2
   Metodo sugerido: Biseccion en [0,3] o Newton con x0=1

Funcion: math.sin(x)
   Raiz: 0
   Metodo sugerido: Biseccion en [-1,1] o Newton con x0=0.5

Funcion: x**3 - 2*x - 5
   Raiz: ≈ 2.0946
   Metodo sugerido: Newton con x0=2 o Secante con x0=1, x1=3

Funcion: math.exp(x) - 3*x
   Raices: ≈ 0.619 y 1.512
   Metodo sugerido: Biseccion en [0,1] y [1,2]

Funcion: x**4 - 10*x**2 + 9
   Raices: 1, -1, 3, -3
   Metodo sugerido: Biseccion o Regula Falsi en intervalos adecuados

Ejemplos de funciones mas complejas.

Funcion: x**3 - 4*x
   Raices: -2, 0, 2
   Metodo sugerido: Biseccion en [-3,-1], [-1,1], [1,3] o Newton con x0=1

Funcion: math.cos(x) - x
   Raiz: ≈ 0.7391
   Metodo sugerido: Punto Fijo con g(x)=math.cos(x), x0=0.5 o Newton con x0=0.7

Funcion: math.tan(x) - x
   Raices: 0, ≈ 4.493, ≈ 7.725
   Metodo sugerido: Biseccion en [4,5] o Secante con x0=4, x1=4.5

Funcion: math.exp(-x) - x
   Raiz: ≈ 0.5671
   Metodo sugerido: Punto Fijo con g(x)=math.exp(-x), x0=0.5 o Newton con x0=0.5

Funcion: x*math.log(x) - 1
   Raiz: ≈ 1.7632
   Metodo sugerido: Newton con x0=1.5 o Secante con x0=1, x1=2

Funcion: x**5 - 3*x - 1
   Raiz: ≈ 1.3888
   Metodo sugerido: Newton con x0=1.5 o Biseccion en [1,2]

Funcion: math.sin(x) - x**2 + 1
   Raiz: ≈ 1.4096
   Metodo sugerido: Biseccion en [1,2] o Secante con x0=1, x1=1.5

Funcion: (x-2)**3
   Raiz: 2 (triple)
   Metodo sugerido: Newton con x0=2.5 o Muller con x0=1.5, x1=2, x2=2.5

================================================================================
                         RESOLUCION DE PROBLEMAS
================================================================================

ERROR: "No hay cambio de signo en el intervalo"
   Solucion: Elija un intervalo [a,b] donde f(a) y f(b) tengan signos opuestos

ERROR: "El metodo no converge"
   Posibles causas y soluciones:
   1. Puntos iniciales muy lejanos -> Acercarse a la raiz
   2. Funcion con pendiente cercana a cero -> Usar otro metodo
   3. Maximo de iteraciones insuficiente -> Aumentar el valor

ERROR: "Division por cero"
   Causa: Denominador muy pequeno
   Solucion: Cambiar puntos iniciales o usar otro metodo

================================================================================
                          CRITERIOS DE CONVERGENCIA
================================================================================

El programa verifica dos condiciones para detenerse:
   1. |f(x)| < tolerancia (funcion cercana a cero)
   2. Error absoluto < tolerancia (cambio muy pequeno)

Tolerancia recomendada: 0.01 Para problemas basicos
                        
Si se necesita mas precicion:   1e-4 para estimaciones rapidas
                                1e-6 para uso general
                                1e-8 para alta precision                        

================================================================================
                               TIPS IMPORTANTES
================================================================================

1. Para funciones con multiples raices:
   - Use diferentes intervalos o puntos iniciales
   - Grafique mentalmente la funcion para ubicar las raices

2. Metodos recomendados segun el caso:
   - Funciones continuas y cambio de signo claro: Biseccion
   - Funciones suaves y derivada conocida: Newton-Raphson
   - Funciones complicadas o sin derivada: Secante
   - Raices complejas o polinomios: Muller

3. Si un metodo no converge:
   - Pruebe con otro metodo
   - Cambie los valores iniciales
   - Aumente maximo de iteraciones
   - Verifique que la funcion este bien escrita

================================================================================
"""
        
        help_text_area = scrolledtext.ScrolledText(help_frame, wrap=tk.WORD, 
                                                   font=('Consolas', 10), bg='white', fg='#2c3e50')
        help_text_area.insert(1.0, help_content)
        help_text_area.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
    
    def mostrar_ejemplo(self):
        """Muestra un ejemplo en la entrada de funcion"""
        ejemplos = [
            "x**2 - 4",
            "math.sin(x)",
            "x**3 - 2*x - 5",
            "math.exp(x) - 3*x"
        ]
        # Crear ventana de seleccion
        ejemplo_win = tk.Toplevel(self.root)
        ejemplo_win.title("Seleccionar Ejemplo")
        ejemplo_win.geometry("300x200")
        ejemplo_win.configure(bg='white')
        
        tk.Label(ejemplo_win, text="Seleccione una funcion de ejemplo:", 
                bg='white', font=('Arial', 10)).pack(pady=10)
        
        for ej in ejemplos:
            btn = tk.Button(ejemplo_win, text=ej, command=lambda e=ej: self.cargar_ejemplo(e, ejemplo_win),
                          bg='#ecf0f1', fg='#2c3e50', font=('Consolas', 9),
                          relief=tk.RAISED, bd=1, cursor='hand2')
            btn.pack(pady=5, padx=20, fill=tk.X)
    
    def cargar_ejemplo(self, ejemplo, ventana):
        self.funcion_var.set(ejemplo)
        ventana.destroy()
    
    def cambiar_campos(self, event=None):
        # Limpiar contenedor de parametros
        for widget in self.params_container.winfo_children():
            widget.destroy()
        
        metodo = self.metodo_var.get()
        
        # Titulo del metodo
        self.metodo_titulo_label = tk.Label(self.params_container, 
                                           text=metodo.upper(),
                                           font=('Arial', 12, 'bold'),
                                           bg='#3498db', fg='white',
                                           relief=tk.RAISED, bd=1)
        self.metodo_titulo_label.pack(fill=tk.X, pady=(0,15))
        
        if metodo == "Biseccion" or metodo == "Regula Falsi":
            frame = tk.LabelFrame(self.params_container, text="Intervalo de busqueda", 
                                 font=('Arial', 10, 'bold'), bg='white', fg='#2c3e50')
            frame.pack(fill=tk.X, pady=5)
            
            inner_frame = tk.Frame(frame, bg='white')
            inner_frame.pack(padx=10, pady=10)
            
            tk.Label(inner_frame, text="Limite inferior (a):", font=('Arial', 10), 
                    bg='white').grid(row=0, column=0, sticky=tk.W, pady=5)
            tk.Entry(inner_frame, textvariable=self.a_var, width=15, 
                    font=('Consolas', 10), relief=tk.SOLID, bd=1).grid(row=0, column=1, padx=10)
            
            tk.Label(inner_frame, text="Limite superior (b):", font=('Arial', 10), 
                    bg='white').grid(row=1, column=0, sticky=tk.W, pady=5)
            tk.Entry(inner_frame, textvariable=self.b_var, width=15, 
                    font=('Consolas', 10), relief=tk.SOLID, bd=1).grid(row=1, column=1, padx=10)
            
            tk.Label(inner_frame, text="Requisito: f(a) * f(b) < 0", 
                    font=('Arial', 9, 'italic'), bg='white', fg='#e67e22').grid(row=2, column=0, columnspan=2, pady=10)
            
        elif metodo == "Secante":
            frame = tk.LabelFrame(self.params_container, text="Puntos iniciales", 
                                 font=('Arial', 10, 'bold'), bg='white', fg='#2c3e50')
            frame.pack(fill=tk.X, pady=5)
            
            inner_frame = tk.Frame(frame, bg='white')
            inner_frame.pack(padx=10, pady=10)
            
            tk.Label(inner_frame, text="x0:", font=('Arial', 10), 
                    bg='white').grid(row=0, column=0, sticky=tk.W, pady=5)
            tk.Entry(inner_frame, textvariable=self.x0_var, width=15, 
                    font=('Consolas', 10), relief=tk.SOLID, bd=1).grid(row=0, column=1, padx=10)
            
            tk.Label(inner_frame, text="x1:", font=('Arial', 10), 
                    bg='white').grid(row=1, column=0, sticky=tk.W, pady=5)
            tk.Entry(inner_frame, textvariable=self.x1_var, width=15, 
                    font=('Consolas', 10), relief=tk.SOLID, bd=1).grid(row=1, column=1, padx=10)
            
        elif metodo == "Muller":
            frame = tk.LabelFrame(self.params_container, text="Tres puntos iniciales", 
                                 font=('Arial', 10, 'bold'), bg='white', fg='#2c3e50')
            frame.pack(fill=tk.X, pady=5)
            
            inner_frame = tk.Frame(frame, bg='white')
            inner_frame.pack(padx=10, pady=10)
            
            tk.Label(inner_frame, text="x0:", font=('Arial', 10), 
                    bg='white').grid(row=0, column=0, sticky=tk.W, pady=5)
            tk.Entry(inner_frame, textvariable=self.x0_var, width=10, 
                    font=('Consolas', 10), relief=tk.SOLID, bd=1).grid(row=0, column=1, padx=5)
            
            tk.Label(inner_frame, text="x1:", font=('Arial', 10), 
                    bg='white').grid(row=0, column=2, sticky=tk.W, pady=5)
            tk.Entry(inner_frame, textvariable=self.x1_var, width=10, 
                    font=('Consolas', 10), relief=tk.SOLID, bd=1).grid(row=0, column=3, padx=5)
            
            tk.Label(inner_frame, text="x2:", font=('Arial', 10), 
                    bg='white').grid(row=0, column=4, sticky=tk.W, pady=5)
            tk.Entry(inner_frame, textvariable=self.x2_var, width=10, 
                    font=('Consolas', 10), relief=tk.SOLID, bd=1).grid(row=0, column=5, padx=5)
            
        elif metodo == "Punto Fijo":
            frame = tk.LabelFrame(self.params_container, text="Configuracion de iteracion", 
                                 font=('Arial', 10, 'bold'), bg='white', fg='#2c3e50')
            frame.pack(fill=tk.X, pady=5)
            
            inner_frame = tk.Frame(frame, bg='white')
            inner_frame.pack(padx=10, pady=10)
            
            tk.Label(inner_frame, text="Punto inicial x0:", font=('Arial', 10), 
                    bg='white').grid(row=0, column=0, sticky=tk.W, pady=5)
            tk.Entry(inner_frame, textvariable=self.x0_var, width=15, 
                    font=('Consolas', 10), relief=tk.SOLID, bd=1).grid(row=0, column=1, padx=10)
            
            tk.Label(inner_frame, text="g(x) = (funcion de iteracion):", font=('Arial', 10), 
                    bg='white').grid(row=1, column=0, sticky=tk.W, pady=5)
            self.g_funcion = tk.Entry(inner_frame, width=40, font=('Consolas', 10), 
                                     relief=tk.SOLID, bd=1)
            self.g_funcion.grid(row=1, column=1, padx=10)
            self.g_funcion.insert(0, "")
            
            tk.Label(inner_frame, text="Requisito: x = g(x)", 
                    font=('Arial', 9, 'italic'), bg='white', fg='#e67e22').grid(row=2, column=0, columnspan=2, pady=10)
            
        elif metodo == "Newton-Raphson":
            frame = tk.LabelFrame(self.params_container, text="Configuracion inicial", 
                                 font=('Arial', 10, 'bold'), bg='white', fg='#2c3e50')
            frame.pack(fill=tk.X, pady=5)
            
            inner_frame = tk.Frame(frame, bg='white')
            inner_frame.pack(padx=10, pady=10)
            
            tk.Label(inner_frame, text="Punto inicial x0:", font=('Arial', 10), 
                    bg='white').grid(row=0, column=0, sticky=tk.W, pady=5)
            tk.Entry(inner_frame, textvariable=self.x0_var, width=15, 
                    font=('Consolas', 10), relief=tk.SOLID, bd=1).grid(row=0, column=1, padx=10)
            
            tk.Label(inner_frame, text="La derivada se calcula automaticamente", 
                    font=('Arial', 9, 'italic'), bg='white', fg='#3498db').grid(row=1, column=0, columnspan=2, pady=10)
    
    def evaluar_funcion(self, x, expr=None):
        if expr is None:
            expr = self.funcion_var.get().strip()
            if not expr:
                return None
        
        try:
            namespace = {"x": x, "math": math, "__builtins__": {}}
            resultado = eval(expr, namespace)
            return resultado
        except Exception as e:
            return None
    
    def derivada(self, x):
        h = 1e-7
        return (self.evaluar_funcion(x + h) - self.evaluar_funcion(x - h)) / (2 * h)
    
    def agregar_paso(self, texto):
        """Agrega un paso al procedimiento"""
        self.text_resultado.insert(tk.END, texto + "\n", "step")
        self.text_resultado.see(tk.END)
    
    def biseccion(self, a, b, tol, max_iter):
        resultados = []
        iteraciones = []
        
        self.agregar_paso("Paso 1: Verificando condicion inicial f(a)*f(b) < 0")
        fa = self.evaluar_funcion(a)
        fb = self.evaluar_funcion(b)
        self.agregar_paso(f"   f({a}) = {fa:.6f}")
        self.agregar_paso(f"   f({b}) = {fb:.6f}")
        self.agregar_paso(f"   f(a)*f(b) = {fa*fb:.6f}")
        
        if fa * fb >= 0:
            return None, "No hay cambio de signo en el intervalo", []
        
        self.agregar_paso("Paso 2: Condicion cumplida, iniciando iteraciones\n")
        
        for i in range(max_iter):
            self.agregar_paso(f"Iteracion {i+1}:")
            self.agregar_paso(f"   Calculando punto medio c = (a + b)/2")
            
            c = (a + b) / 2
            error_abs = abs(b - a) / 2
            fc = self.evaluar_funcion(c)
            
            self.agregar_paso(f"   c = ({a:.8f} + {b:.8f})/2 = {c:.8f}")
            self.agregar_paso(f"   f(c) = {fc:.6f}")
            self.agregar_paso(f"   Error actual = {error_abs:.6f}")
            
            iteracion_info = {
                'iter': i+1,
                'x': c,
                'fx': fc,
                'error': error_abs,
                'a': a,
                'b': b
            }
            iteraciones.append(iteracion_info)
            
            if abs(fc) < tol or error_abs < tol:
                self.agregar_paso(f"\n   Criterio de convergencia cumplido!")
                return c, "", iteraciones
            
            if fa * fc < 0:
                b = c
                self.agregar_paso(f"   f(a)*f(c) < 0, nuevo intervalo: [{a:.8f}, {b:.8f}]\n")
            else:
                a = c
                fa = fc
                self.agregar_paso(f"   f(a)*f(c) > 0, nuevo intervalo: [{a:.8f}, {b:.8f}]\n")
        
        return c, "", iteraciones
    
    def secante(self, x0, x1, tol, max_iter):
        resultados = []
        iteraciones = []
        
        self.agregar_paso(f"Paso 1: Puntos iniciales x0 = {x0}, x1 = {x1}\n")
        
        for i in range(max_iter):
            self.agregar_paso(f"Iteracion {i+1}:")
            self.agregar_paso(f"   Calculando f(x0) y f(x1)")
            
            fx0 = self.evaluar_funcion(x0)
            fx1 = self.evaluar_funcion(x1)
            
            self.agregar_paso(f"   f(x0) = {fx0:.6f}")
            self.agregar_paso(f"   f(x1) = {fx1:.6f}")
            
            if abs(fx1 - fx0) < 1e-12:
                return None, "Division por cero", []
            
            self.agregar_paso(f"   Calculando x2 = x1 - f(x1)*(x1 - x0)/(f(x1)-f(x0))")
            x2 = x1 - fx1 * (x1 - x0) / (fx1 - fx0)
            error_abs = abs(x2 - x1)
            
            self.agregar_paso(f"   x2 = {x2:.8f}")
            self.agregar_paso(f"   Error = |x2 - x1| = {error_abs:.6f}")
            
            iteracion_info = {
                'iter': i+1,
                'x': x2,
                'fx': self.evaluar_funcion(x2),
                'error': error_abs
            }
            iteraciones.append(iteracion_info)
            
            if abs(self.evaluar_funcion(x2)) < tol or error_abs < tol:
                self.agregar_paso(f"\n   Convergencia alcanzada!")
                return x2, "", iteraciones
            
            x0, x1 = x1, x2
            self.agregar_paso(f"   Actualizando: x0 = {x0:.8f}, x1 = {x1:.8f}\n")
        
        return x2, "", iteraciones
    
    def regula_falsi(self, a, b, tol, max_iter):
        resultados = []
        iteraciones = []
        
        self.agregar_paso(f"Paso 1: Intervalo inicial [{a}, {b}]")
        fa = self.evaluar_funcion(a)
        fb = self.evaluar_funcion(b)
        self.agregar_paso(f"   f({a}) = {fa:.6f}")
        self.agregar_paso(f"   f({b}) = {fb:.6f}\n")
        
        if fa * fb >= 0:
            return None, "No hay cambio de signo", []
        
        # Variable para detectar estancamiento en Regula Falsi
        ultimo_c = None
        conteo_estancado = 0
        
        for i in range(max_iter):
            self.agregar_paso(f"Iteracion {i+1}:")
            self.agregar_paso(f"   Calculando c = b - f(b)*(b - a)/(f(b)-f(a))")
            
            c = b - fb * (b - a) / (fb - fa)
            fc = self.evaluar_funcion(c)
            error_abs = abs(fc)
            
            self.agregar_paso(f"   c = {c:.8f}")
            self.agregar_paso(f"   f(c) = {fc:.6f}")
            self.agregar_paso(f"   Error = {error_abs:.6f}")
            
            # Detectar estancamiento y aplicar biseccion temporal
            if ultimo_c is not None and abs(c - ultimo_c) < 1e-12:
                conteo_estancado += 1
                if conteo_estancado >= 3:
                    self.agregar_paso(f"   Metodo estancado, aplicando biseccion para salir")
                    c = (a + b) / 2
                    fc = self.evaluar_funcion(c)
                    self.agregar_paso(f"   Nuevo c por biseccion: {c:.8f}")
                    conteo_estancado = 0
            else:
                conteo_estancado = 0
                ultimo_c = c
            
            iteracion_info = {
                'iter': i+1,
                'x': c,
                'fx': fc,
                'error': error_abs,
                'a': a,
                'b': b
            }
            iteraciones.append(iteracion_info)
            
            if abs(fc) < tol:
                return c, "", iteraciones
            
            if fa * fc < 0:
                b = c
                fb = fc
                self.agregar_paso(f"   Nueva cota superior: b = {b:.8f}\n")
            else:
                a = c
                fa = fc
                self.agregar_paso(f"   Nueva cota inferior: a = {a:.8f}\n")
        
        return c, "", iteraciones
    
    def muller(self, x0, x1, x2, tol, max_iter):
        resultados = []
        iteraciones = []
        
        self.agregar_paso(f"Paso 1: Puntos iniciales x0 = {x0}, x1 = {x1}, x2 = {x2}\n")
        
        for i in range(max_iter):
            self.agregar_paso(f"Iteracion {i+1}:")
            
            f0 = self.evaluar_funcion(x0)
            f1 = self.evaluar_funcion(x1)
            f2 = self.evaluar_funcion(x2)
            
            self.agregar_paso(f"   f(x0) = {f0:.6f}")
            self.agregar_paso(f"   f(x1) = {f1:.6f}")
            self.agregar_paso(f"   f(x2) = {f2:.6f}")
            
            h0 = x1 - x0
            h1 = x2 - x1
            
            d0 = (f1 - f0) / h0
            d1 = (f2 - f1) / h1
            
            a = (d1 - d0) / (h1 + h0)
            b = a * h1 + d1
            c = f2
            
            discriminante = b**2 - 4*a*c
            
            self.agregar_paso(f"   Coeficientes: a = {a:.6f}, b = {b:.6f}, c = {c:.6f}")
            self.agregar_paso(f"   Discriminante = {discriminante:.6f}")
            
            if discriminante < 0:
                raiz_disc = math.sqrt(abs(discriminante))
                if b >= 0:
                    denominador = b + raiz_disc
                else:
                    denominador = b - raiz_disc
                self.agregar_paso(f"   Discriminante negativo (raices complejas)")
            else:
                raiz_disc = math.sqrt(discriminante)
                if abs(b + raiz_disc) > abs(b - raiz_disc):
                    denominador = b + raiz_disc
                else:
                    denominador = b - raiz_disc
            
            if abs(denominador) < 1e-12:
                return None, "Denominador cercano a cero", []
            
            dx = -2*c / denominador
            x3 = x2 + dx
            error_abs = abs(dx)
            
            self.agregar_paso(f"   dx = {dx:.8f}")
            self.agregar_paso(f"   x3 = {x3:.8f}")
            self.agregar_paso(f"   Error = {error_abs:.6f}")
            
            iteracion_info = {
                'iter': i+1,
                'x': x3,
                'fx': self.evaluar_funcion(x3),
                'error': error_abs
            }
            iteraciones.append(iteracion_info)
            
            if abs(self.evaluar_funcion(x3)) < tol or error_abs < tol:
                self.agregar_paso(f"\n   Convergencia alcanzada!")
                return x3, "", iteraciones
            
            x0, x1, x2 = x1, x2, x3
            self.agregar_paso(f"   Actualizando puntos: x0={x0:.8f}, x1={x1:.8f}, x2={x2:.8f}\n")
        
        return x2, "", iteraciones
    
    def punto_fijo(self, x0, tol, max_iter):
        resultados = []
        iteraciones = []
        g_expr = self.g_funcion.get().strip()
        
        if not g_expr:
            return None, "No se ha definido g(x)", []
        
        # Verificar condicion de convergencia (solo advertencia, no bloqueo)
        self.agregar_paso("Verificando condicion de convergencia |g'(x)| < 1")
        try:
            h = 1e-7
            g0 = eval(g_expr, {"x": x0, "math": math})
            g1 = eval(g_expr, {"x": x0 + h, "math": math})
            g_deriv = abs((g1 - g0) / h)
            
            self.agregar_paso(f"   |g'({x0})| = {g_deriv:.6f}")
            if g_deriv >= 1:
                self.agregar_paso(f"   ADVERTENCIA: |g'(x)| >= 1, el metodo podria no converger\n")
            else:
                self.agregar_paso(f"   Condicion de convergencia cumplida\n")
        except:
            self.agregar_paso("   No se pudo verificar la condicion de convergencia\n")
        
        self.agregar_paso(f"Punto inicial x0 = {x0}")
        self.agregar_paso(f"Funcion de iteracion: g(x) = {g_expr}\n")
        
        for i in range(max_iter):
            self.agregar_paso(f"Iteracion {i+1}:")
            self.agregar_paso(f"   Calculando x1 = g(x0)")
            
            try:
                x1 = eval(g_expr, {"x": x0, "math": math})
                error_abs = abs(x1 - x0)
                
                self.agregar_paso(f"   x1 = {x1:.8f}")
                self.agregar_paso(f"   Error = |x1 - x0| = {error_abs:.6f}")
                
                iteracion_info = {
                    'iter': i+1,
                    'x': x1,
                    'fx': self.evaluar_funcion(x1),
                    'error': error_abs
                }
                iteraciones.append(iteracion_info)
                
                if error_abs < tol:
                    self.agregar_paso(f"\n   Convergencia alcanzada!")
                    return x1, "", iteraciones
                
                x0 = x1
                self.agregar_paso(f"   Actualizando: x0 = {x0:.8f}\n")
            except Exception as e:
                return None, f"Error evaluando g(x): {str(e)}", []
        
        return x0, "", iteraciones
    
    def newton_raphson(self, x0, tol, max_iter):
        resultados = []
        iteraciones = []
        
        self.agregar_paso(f"Paso 1: Punto inicial x0 = {x0}\n")
        
        for i in range(max_iter):
            self.agregar_paso(f"Iteracion {i+1}:")
            self.agregar_paso(f"   Calculando f(x0) y f'(x0)")
            
            fx = self.evaluar_funcion(x0)
            dfx = self.derivada(x0)
            
            self.agregar_paso(f"   f(x0) = {fx:.6f}")
            self.agregar_paso(f"   f'(x0) = {dfx:.6f}")
            
            if abs(dfx) < 1e-12:
                return None, "Derivada muy cercana a cero", []
            
            self.agregar_paso(f"   Calculando x1 = x0 - f(x0)/f'(x0)")
            x1 = x0 - fx / dfx
            error_abs = abs(x1 - x0)
            
            self.agregar_paso(f"   x1 = {x1:.8f}")
            self.agregar_paso(f"   Error = {error_abs:.6f}")
            
            iteracion_info = {
                'iter': i+1,
                'x': x1,
                'fx': self.evaluar_funcion(x1),
                'error': error_abs,
                'derivada': dfx
            }
            iteraciones.append(iteracion_info)
            
            if abs(self.evaluar_funcion(x1)) < tol or error_abs < tol:
                self.agregar_paso(f"\n   Convergencia alcanzada!")
                return x1, "", iteraciones
            
            x0 = x1
            self.agregar_paso(f"   Actualizando: x0 = {x0:.8f}\n")
        
        return x0, "", iteraciones
    
    def validar_parametros_metodo(self, metodo):
        """Valida que todos los parametros necesarios esten presentes"""
        if metodo == "Biseccion" or metodo == "Regula Falsi":
            if not self.a_var.get().strip() or not self.b_var.get().strip():
                return False, "Ingrese los limites del intervalo [a, b]"
        elif metodo == "Secante":
            if not self.x0_var.get().strip() or not self.x1_var.get().strip():
                return False, "Ingrese los puntos iniciales x0 y x1"
        elif metodo == "Muller":
            if not self.x0_var.get().strip() or not self.x1_var.get().strip() or not self.x2_var.get().strip():
                return False, "Ingrese los tres puntos iniciales x0, x1, x2"
        elif metodo == "Punto Fijo":
            if not self.x0_var.get().strip():
                return False, "Ingrese el punto inicial x0"
            if not hasattr(self, 'g_funcion') or not self.g_funcion.get().strip():
                return False, "Ingrese la funcion de iteracion g(x)"
        elif metodo == "Newton-Raphson":
            if not self.x0_var.get().strip():
                return False, "Ingrese el punto inicial x0"
        return True, ""
    
    def calcular_raiz(self):
        metodo = self.metodo_var.get()
        if not metodo:
            messagebox.showwarning("Advertencia", "Seleccione un metodo")
            return
        
        funcion = self.funcion_var.get().strip()
        if not funcion:
            messagebox.showwarning("Advertencia", "Ingrese una funcion f(x)")
            return
        
        # Validar parametros especificos del metodo
        valido, mensaje = self.validar_parametros_metodo(metodo)
        if not valido:
            messagebox.showwarning("Advertencia", mensaje)
            return
        
        try:
            tolerancia = float(self.tolerancia_var.get())
            max_iter = int(self.max_iter_var.get())
            
            # Limpiar textos
            self.text_resultado.delete(1.0, tk.END)
            self.summary_text.delete(1.0, tk.END)
            
            # Verificar que la funcion sea valida
            try:
                self.evaluar_funcion(0)
            except Exception as e:
                messagebox.showerror("Error", f"La funcion ingresada no es valida:\n{str(e)}")
                return
            
            # Encabezado principal
            self.text_resultado.insert(tk.END, "="*90 + "\n", "header")
            self.text_resultado.insert(tk.END, f" METODO DE {metodo.upper()}\n", "header")
            self.text_resultado.insert(tk.END, "="*90 + "\n\n", "header")
            
            self.text_resultado.insert(tk.END, f"Funcion: f(x) = {funcion}\n", "info")
            self.text_resultado.insert(tk.END, f"Tolerancia: {tolerancia:.2e}\n", "info")
            self.text_resultado.insert(tk.END, f"Max iteraciones: {max_iter}\n", "info")
            self.text_resultado.insert(tk.END, f"Fecha y hora: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n", "info")
            self.text_resultado.insert(tk.END, "\n" + "-"*90 + "\n\n", "iteration")
            
            raiz = None
            iteraciones = []
            
            # Ejecutar metodo seleccionado
            if metodo == "Biseccion":
                a = float(self.a_var.get())
                b = float(self.b_var.get())
                raiz, _, iteraciones = self.biseccion(a, b, tolerancia, max_iter)
                
            elif metodo == "Regula Falsi":
                a = float(self.a_var.get())
                b = float(self.b_var.get())
                raiz, _, iteraciones = self.regula_falsi(a, b, tolerancia, max_iter)
                
            elif metodo == "Secante":
                x0 = float(self.x0_var.get())
                x1 = float(self.x1_var.get())
                raiz, _, iteraciones = self.secante(x0, x1, tolerancia, max_iter)
                
            elif metodo == "Muller":
                x0 = float(self.x0_var.get())
                x1 = float(self.x1_var.get())
                x2 = float(self.x2_var.get())
                raiz, _, iteraciones = self.muller(x0, x1, x2, tolerancia, max_iter)
                
            elif metodo == "Punto Fijo":
                x0 = float(self.x0_var.get())
                raiz, _, iteraciones = self.punto_fijo(x0, tolerancia, max_iter)
                
            elif metodo == "Newton-Raphson":
                x0 = float(self.x0_var.get())
                raiz, _, iteraciones = self.newton_raphson(x0, tolerancia, max_iter)
            
            # Mostrar resumen
            self.summary_text.insert(tk.END, "="*70 + "\n", "header")
            self.summary_text.insert(tk.END, f" RESUMEN - {metodo}\n", "header")
            self.summary_text.insert(tk.END, "="*70 + "\n\n", "header")
            
            if raiz is not None:
                self.summary_text.insert(tk.END, f"ESTADO: Convergencia exitosa\n\n", "success")
                self.summary_text.insert(tk.END, f"RAIZ ENCONTRADA: {raiz:.12f}\n", "success")
                self.summary_text.insert(tk.END, f"VALOR DE LA FUNCION: f(raiz) = {self.evaluar_funcion(raiz):.2e}\n")
                self.summary_text.insert(tk.END, f"TOTAL DE ITERACIONES: {len(iteraciones)}\n")
                if iteraciones:
                    self.summary_text.insert(tk.END, f"ERROR FINAL: {iteraciones[-1]['error']:.4e}\n")
                
                # Mostrar ultimas iteraciones
                if len(iteraciones) > 0:
                    self.summary_text.insert(tk.END, "\n" + "-"*70 + "\n")
                    self.summary_text.insert(tk.END, "ULTIMAS 5 ITERACIONES:\n\n")
                    self.summary_text.insert(tk.END, "Iter     Valor de x            f(x)                Error\n")
                    self.summary_text.insert(tk.END, "-"*70 + "\n")
                    
                    for iter_info in iteraciones[-5:]:
                        self.summary_text.insert(tk.END, f"{iter_info['iter']:3d}   {iter_info['x']:12.8f}   {iter_info['fx']:12.4e}   {iter_info['error']:12.4e}\n")
                
                # Mensaje final en procedimiento
                self.text_resultado.insert(tk.END, "\n" + "-"*90 + "\n", "iteration")
                self.text_resultado.insert(tk.END, f"\nRESULTADO FINAL:\n", "success")
                self.text_resultado.insert(tk.END, f"   Raiz encontrada: {raiz:.12f}\n", "success")
                self.text_resultado.insert(tk.END, f"   f(raiz) = {self.evaluar_funcion(raiz):.2e}\n", "success")
                self.text_resultado.insert(tk.END, f"   Iteraciones totales: {len(iteraciones)}\n", "success")
                
            else:
                self.summary_text.insert(tk.END, f"ESTADO: No convergio\n\n", "error")
                self.summary_text.insert(tk.END, f"SUGERENCIAS:\n", "info")
                self.summary_text.insert(tk.END, "  1. Verifique los parametros iniciales\n")
                self.summary_text.insert(tk.END, "  2. Aumente el numero maximo de iteraciones\n")
                self.summary_text.insert(tk.END, "  3. Cambie los valores iniciales\n")
                self.summary_text.insert(tk.END, "  4. Verifique que la funcion sea continua\n")
                
                self.text_resultado.insert(tk.END, "\n" + "-"*90 + "\n", "error")
                self.text_resultado.insert(tk.END, f"\nERROR: El metodo no convergio\n", "error")
                
        except ValueError as e:
            messagebox.showerror("Error", f"Error en los parametros numericos:\n{str(e)}")
        except Exception as e:
            messagebox.showerror("Error", f"Error inesperado:\n{str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = BuscadorRaices(root)
    root.mainloop()