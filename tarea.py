import tkinter as tk
from tkinter import messagebox, simpledialog, scrolledtext
import pickle
import os
from datetime import datetime

class Pagina:
    def __init__(self, numero, contenido):
        self.numero = numero
        self.contenido = contenido
    
    def mostrarContenido(self):
        return "Pagina " + str(self.numero) + ": " + self.contenido


class Autor:
    def __init__(self, nombre, nacionalidad):
        self.nombre = nombre
        self.nacionalidad = nacionalidad
    
    def mostrarInfo(self):
        return "Autor: " + self.nombre + " - Nacionalidad: " + self.nacionalidad

class Estudiante:
    def __init__(self, codigo, nombre):
        self.codigo = codigo
        self.nombre = nombre
    
    def mostrarInfo(self):
        return "Estudiante: " + self.nombre + " - Codigo: " + str(self.codigo)

class Horario:
    def __init__(self, dias_apertura, hora_apertura, hora_cierre):
        self.dias_apertura = dias_apertura
        self.hora_apertura = hora_apertura
        self.hora_cierre = hora_cierre
    
    def mostrarHorario(self):
        return "Horario: " + self.dias_apertura + " de " + self.hora_apertura + " a " + self.hora_cierre

class Libro:
    def __init__(self, titulo, isbn):
        self.titulo = titulo
        self.isbn = isbn
        self.paginas = []  # COMP
    
    def agregarPagina(self, numero, contenido):
        pagina = Pagina(numero, contenido)
        self.paginas.append(pagina)
    
    def leer(self):
        contenido = "Leyendo libro: " + self.titulo + "\n"
        for pagina in self.paginas:
            contenido += pagina.mostrarContenido() + "\n"
        return contenido

class Prestamo:
    def __init__(self, estudiante, libro):
        self.fecha_prestamo = datetime.now()
        self.fecha_devolucion = None
        self.estudiante = estudiante  # AS
        self.libro = libro  # AS
    
    def mostrarInfo(self):
        return "Prestamo - Estudiante: " + self.estudiante.nombre + " - Libro: " + self.libro.titulo

class Biblioteca:
    def __init__(self, nombre):
        self.nombre = nombre
        self.libros = []  # AGREG
        self.autores = []  # AGREG
        self.estudiantes = []  # AGREG
        self.prestamos_activos = []
        self.horario_atencion = Horario("Lunes a Viernes", "08:00", "20:00")  # COMP
    
    def agregarLibro(self, libro):
        self.libros.append(libro)
    
    def agregarAutor(self, autor):
        self.autores.append(autor)
    
    def agregarEstudiante(self, estudiante):
        self.estudiantes.append(estudiante)
    
    def prestarLibro(self, estudiante, libro):
        prestamo = Prestamo(estudiante, libro)
        self.prestamos_activos.append(prestamo)
        return prestamo
    
    def mostrarEstado(self):
        estado = "=== ESTADO BIBLIOTECA ===\n"
        estado += "Nombre: " + self.nombre + "\n"
        estado += "Libros disponibles: " + str(len(self.libros)) + "\n"
        estado += "Autores registrados: " + str(len(self.autores)) + "\n"
        estado += "Estudiantes registrados: " + str(len(self.estudiantes)) + "\n"
        estado += "Prestamos activos: " + str(len(self.prestamos_activos)) + "\n"
        estado += self.horario_atencion.mostrarHorario() + "\n"
        return estado
    
    def cerrarBiblioteca(self):
        self.prestamos_activos = []

class Persistencia:
    @staticmethod
    def guardar_biblioteca(biblioteca, archivo="biblioteca.dat"):
        try:
            with open(archivo, 'wb') as file:
                pickle.dump(biblioteca, file)
            return True
        except Exception as e:
            print("Error al guardar:", e)
            return False
    
    @staticmethod
    def cargar_biblioteca(archivo="biblioteca.dat"):
        try:
            with open(archivo, 'rb') as file:
                return pickle.load(file)
        except FileNotFoundError:
            return None
        except Exception as e:
            print("Error al cargar:", e)
            return None

# TKINTER
class InterfazBiblioteca:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Biblioteca Universitaria")
        self.root.geometry("800x600")
        
        # Cargar o crear
        self.biblioteca = Persistencia.cargar_biblioteca()
        if not self.biblioteca:
            self.biblioteca = Biblioteca("Biblioteca UMSA")
            #ejemplo
            self._crear_datos_ejemplo()
        
        self.crear_interfaz()
    
    def _crear_datos_ejemplo(self):
        # autores
        autor1 = Autor("Gabriel Garcia Marquez", "Colombiano")
        autor2 = Autor("Mario Vargas Llosa", "Peruano")
        self.biblioteca.agregarAutor(autor1)
        self.biblioteca.agregarAutor(autor2)
        
        # Crear páginas
        libro1 = Libro("Cien años de soledad", "978-8437604947")
        libro1.agregarPagina(1, "Muchos años después...")
        libro1.agregarPagina(2, "Continuación de la historia...")
        self.biblioteca.agregarLibro(libro1)
        
        libro2 = Libro("La ciudad y los perros", "978-8466316784")
        libro2.agregarPagina(1, "El jaguar era el más fuerte...")
        self.biblioteca.agregarLibro(libro2)
        
        #estudiantes
        estudiante1 = Estudiante("2023001", "Juan Perez")
        estudiante2 = Estudiante("2023002", "Maria Lopez")
        self.biblioteca.agregarEstudiante(estudiante1)
        self.biblioteca.agregarEstudiante(estudiante2)
    
    def crear_interfaz(self):
    
        main_frame = tk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Título
        titulo = tk.Label(main_frame, text="SISTEMA DE BIBLIOTECA UNIVERSITARIA", 
                         font=("Arial", 16, "bold"))
        titulo.pack(pady=10)
        
    
        self.text_area = scrolledtext.ScrolledText(main_frame, width=80, height=20)
        self.text_area.pack(pady=10)
        
     
        botones_frame = tk.Frame(main_frame)
        botones_frame.pack(pady=10)
        
        # Botones
        btn_estado = tk.Button(botones_frame, text="Mostrar Estado", 
                              command=self.mostrar_estado, width=15)
        btn_estado.grid(row=0, column=0, padx=5)
        
        btn_autores = tk.Button(botones_frame, text="Ver Autores", 
                               command=self.mostrar_autores, width=15)
        btn_autores.grid(row=0, column=1, padx=5)
        
        btn_libros = tk.Button(botones_frame, text="Ver Libros", 
                              command=self.mostrar_libros, width=15)
        btn_libros.grid(row=0, column=2, padx=5)
        
        btn_estudiantes = tk.Button(botones_frame, text="Ver Estudiantes", 
                                   command=self.mostrar_estudiantes, width=15)
        btn_estudiantes.grid(row=0, column=3, padx=5)
        
        #2da
        btn_agregar_libro = tk.Button(botones_frame, text="Agregar Libro", 
                                     command=self.agregar_libro, width=15)
        btn_agregar_libro.grid(row=1, column=0, padx=5, pady=5)
        
        btn_agregar_autor = tk.Button(botones_frame, text="Agregar Autor", 
                                     command=self.agregar_autor, width=15)
        btn_agregar_autor.grid(row=1, column=1, padx=5, pady=5)
        
        btn_agregar_estudiante = tk.Button(botones_frame, text="Agregar Estudiante", 
                                         command=self.agregar_estudiante, width=15)
        btn_agregar_estudiante.grid(row=1, column=2, padx=5, pady=5)
        
        btn_prestar_libro = tk.Button(botones_frame, text="Prestar Libro", 
                                     command=self.prestar_libro, width=15)
        btn_prestar_libro.grid(row=1, column=3, padx=5, pady=5)
        
        # 3ra
        btn_guardar = tk.Button(botones_frame, text="Guardar Datos", 
                               command=self.guardar_datos, width=15, bg="lightgreen")
        btn_guardar.grid(row=2, column=0, padx=5, pady=5)
        
        btn_cerrar = tk.Button(botones_frame, text="Cerrar Biblioteca", 
                              command=self.cerrar_biblioteca, width=15, bg="lightcoral")
        btn_cerrar.grid(row=2, column=1, padx=5, pady=5)
        
        btn_limpiar = tk.Button(botones_frame, text="Limpiar Pantalla", 
                               command=self.limpiar_pantalla, width=15)
        btn_limpiar.grid(row=2, column=2, padx=5, pady=5)
        
        btn_salir = tk.Button(botones_frame, text="Salir", 
                             command=self.salir, width=15, bg="red", fg="white")
        btn_salir.grid(row=2, column=3, padx=5, pady=5)
        
 
        self.mostrar_estado()
    
    def mostrar_estado(self):
        self.text_area.delete(1.0, tk.END)
        self.text_area.insert(tk.END, self.biblioteca.mostrarEstado())
    
    def mostrar_autores(self):
        self.text_area.delete(1.0, tk.END)
        contenido = "=== AUTORES REGISTRADOS ===\n\n"
        for i, autor in enumerate(self.biblioteca.autores, 1):
            contenido += str(i) + ". " + autor.mostrarInfo() + "\n"
        self.text_area.insert(tk.END, contenido)
    
    def mostrar_libros(self):
        self.text_area.delete(1.0, tk.END)
        contenido = "=== LIBROS DISPONIBLES ===\n\n"
        for i, libro in enumerate(self.biblioteca.libros, 1):
            contenido += str(i) + ". " + libro.titulo + " - ISBN: " + libro.isbn + "\n"
        self.text_area.insert(tk.END, contenido)
    
    def mostrar_estudiantes(self):
        self.text_area.delete(1.0, tk.END)
        contenido = "=== ESTUDIANTES REGISTRADOS ===\n\n"
        for i, estudiante in enumerate(self.biblioteca.estudiantes, 1):
            contenido += str(i) + ". " + estudiante.mostrarInfo() + "\n"
        self.text_area.insert(tk.END, contenido)
    
    def agregar_libro(self):
        titulo = simpledialog.askstring("Agregar Libro", "Título del libro:")
        if titulo:
            isbn = simpledialog.askstring("Agregar Libro", "ISBN del libro:")
            if isbn:
                libro = Libro(titulo, isbn)
                self.biblioteca.agregarLibro(libro)
                messagebox.showinfo("Éxito", "Libro agregado ")
                self.mostrar_estado()
    
    def agregar_autor(self):
        nombre = simpledialog.askstring("Agregar Autor", "Nombre del autor:")
        if nombre:
            nacionalidad = simpledialog.askstring("Agregar Autor", "Nacionalidad del autor:")
            if nacionalidad:
                autor = Autor(nombre, nacionalidad)
                self.biblioteca.agregarAutor(autor)
                messagebox.showinfo("Éxito", "Autor agregado")
                self.mostrar_estado()
    
    def agregar_estudiante(self):
        codigo = simpledialog.askstring("Agregar Estudiante", "Código del estudiante:")
        if codigo:
            nombre = simpledialog.askstring("Agregar Estudiante", "Nombre del estudiante:")
            if nombre:
                estudiante = Estudiante(codigo, nombre)
                self.biblioteca.agregarEstudiante(estudiante)
                messagebox.showinfo("Éxito", "Estudiante agregado ")
                self.mostrar_estado()
    
    def prestar_libro(self):
        if not self.biblioteca.estudiantes or not self.biblioteca.libros:
            messagebox.showwarning("Advertencia", "No hay estudiantes o libros registrados")
            return
        
        # estudiante
        estudiantes_str = [est.mostrarInfo() for est in self.biblioteca.estudiantes]
        estudiante_idx = simpledialog.askinteger("Prestar Libro", 
                                               "Seleccione estudiante:\n" + 
                                               "\n".join([f"{i+1}. {est}" for i, est in enumerate(estudiantes_str)]))
        
        if estudiante_idx and 1 <= estudiante_idx <= len(self.biblioteca.estudiantes):
            # libro
            libros_str = [lib.titulo for lib in self.biblioteca.libros]
            libro_idx = simpledialog.askinteger("Prestar Libro", 
                                              "Seleccione libro:\n" + 
                                              "\n".join([f"{i+1}. {lib}" for i, lib in enumerate(libros_str)]))
            
            if libro_idx and 1 <= libro_idx <= len(self.biblioteca.libros):
                estudiante = self.biblioteca.estudiantes[estudiante_idx-1]
                libro = self.biblioteca.libros[libro_idx-1]
                self.biblioteca.prestarLibro(estudiante, libro)
                messagebox.showinfo("Éxito", "Préstamo realizado ")
                self.mostrar_estado()
    
    def guardar_datos(self):
        if Persistencia.guardar_biblioteca(self.biblioteca):
            messagebox.showinfo("Éxito", "Datos guardados ")
        else:
            messagebox.showerror("Error", "Error al guardar los datos")
    
    def cerrar_biblioteca(self):
        self.biblioteca.cerrarBiblioteca()
        messagebox.showinfo("Información", "Biblioteca cerrada. Préstamos eliminados.")
        self.mostrar_estado()
    
    def limpiar_pantalla(self):
        self.text_area.delete(1.0, tk.END)
    
    def salir(self):
        if messagebox.askokcancel("Salir", "¿Desea salir del sistema?"):
            self.guardar_datos()
            self.root.quit()


if __name__ == "__main__":
    root = tk.Tk()
    app = InterfazBiblioteca(root)
    root.mainloop()