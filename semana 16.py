import tkinter as tk
from tkinter import messagebox

def agregar_tarea(event=None):
    tarea = entrada_tarea.get()
    if tarea:
        lista_tareas.insert(tk.END, tarea)
        entrada_tarea.delete(0, tk.END)
    else:
        messagebox.showwarning("Atención", "Escribe una tarea primero.")

def marcar_completada(event=None):
    try:
        indice = lista_tareas.curselection()[0]
        contenido = lista_tareas.get(indice)
        # Si no está marcada ya, le agregamos un check y cambiamos color
        if " (Hecha)" not in contenido:
            lista_tareas.delete(indice)
            lista_tareas.insert(indice, f"{contenido} (Hecha)")
            lista_tareas.itemconfig(indice, fg="gray")
    except IndexError:
        pass

def eliminar_tarea(event=None):
    try:
        indice = lista_tareas.curselection()[0]
        lista_tareas.delete(indice)
    except IndexError:
        pass

def cerrar_app(event=None):
    ventana.destroy()

# Configuración de la Ventana Principal
ventana = tk.Tk()
ventana.title("Gestor de Tareas Pro")
ventana.geometry("300x350")

# --- Componentes de la Interfaz ---
tk.Label(ventana, text="Nueva Tarea:").pack(pady=5)
entrada_tarea = tk.Entry(ventana, width=40)
entrada_tarea.pack(pady=5)
entrada_tarea.focus() # Pone el cursor aquí al iniciar

# Botones
btn_agregar = tk.Button(ventana, text="Añadir (Enter)", command=agregar_tarea)
btn_agregar.pack(pady=5)

lista_tareas = tk.Listbox(ventana, width=50, height=10, selectmode=tk.SINGLE)
lista_tareas.pack(pady=10, padx=10)

btn_completar = tk.Button(ventana, text="Marcar Completada (C)", command=marcar_completada)
btn_completar.pack(side=tk.LEFT, padx=20, pady=10)

btn_eliminar = tk.Button(ventana, text="Eliminar (Supr)", command=eliminar_tarea)
btn_eliminar.pack(side=tk.RIGHT, padx=20, pady=10)

# --- Configuración de Atajos de Teclado (Binds) ---
# <Return> es la tecla Enter
ventana.bind('<Return>', agregar_tarea)
# Tecla C (minúscula y mayúscula) para completar
ventana.bind('<c>', marcar_completada)
ventana.bind('<C>', marcar_completada)
# Tecla Delete o Suprimir para eliminar
ventana.bind('<Delete>', eliminar_tarea)
# Tecla Escape para salir
ventana.bind('<Escape>', cerrar_app)

ventana.mainloop()