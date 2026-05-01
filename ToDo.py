import tkinter as tk
from tkinter import messagebox
from tkcalendar import DateEntry
from datetime import datetime

# Paleta
COLOR_BG = "#F7F9FA"
COLOR_PRIMARY = "#FF3E9B"
COLOR_SECONDARY = "#FF88BA"
COLOR_ACCENT = "#3A8B95"
COLOR_LIGHT = "#66D0BC"
COLOR_TEXT = "#2E2E2E"

tareas = []

# -------------------------
# FUNCIONES
# -------------------------

def agregar_tarea():
    texto = entrada_tarea.get()
    fecha = calendario.get_date()

    if texto == "":
        messagebox.showwarning("Error", "Escribe una tarea")
        return

    tareas.append({
        "texto": texto,
        "fecha": fecha,
        "completada": tk.BooleanVar()
    })

    ordenar_tareas()
    renderizar_tareas()
    entrada_tarea.delete(0, tk.END)

def eliminar_tarea(index):
    tareas.pop(index)
    renderizar_tareas()

def ordenar_tareas():
    tareas.sort(key=lambda t: t["fecha"])

def renderizar_tareas():
    for widget in frame_tareas.winfo_children():
        widget.destroy()

    hoy = datetime.now().date()

    for i, tarea in enumerate(tareas):
        frame = tk.Frame(frame_tareas, bg=COLOR_BG)
        frame.pack(fill="x", pady=4)

        dias = (tarea["fecha"] - hoy).days

        if dias <= 1:
            color = COLOR_PRIMARY
        elif dias <= 3:
            color = COLOR_SECONDARY
        else:
            color = COLOR_ACCENT

        check = tk.Checkbutton(
            frame,
            text=f"{tarea['texto']}  •  {tarea['fecha']}",
            variable=tarea["completada"],
            bg=COLOR_BG,
            fg=color,
            font=("Segoe UI", 11),
            anchor="w",
            selectcolor=COLOR_LIGHT,
            activebackground=COLOR_BG
        )
        check.pack(side="left", fill="x", expand=True)

        btn = tk.Label(
            frame,
            text="✕",
            bg=COLOR_BG,
            fg=COLOR_PRIMARY,
            font=("Arial", 12, "bold"),
            cursor="hand2"
        )
        btn.pack(side="right", padx=5)

        # Hover efecto
        btn.bind("<Enter>", lambda e, b=btn: b.config(fg="black"))
        btn.bind("<Leave>", lambda e, b=btn: b.config(fg=COLOR_PRIMARY))
        btn.bind("<Button-1>", lambda e, i=i: eliminar_tarea(i))

# -------------------------
# UI
# -------------------------

ventana = tk.Tk()
ventana.title("To-Do Minimal Pro")
ventana.geometry("430x520")
ventana.config(bg=COLOR_BG)

# Título
titulo = tk.Label(
    ventana,
    text="To-Do",
    font=("Segoe UI", 20, "bold"),
    bg=COLOR_BG,
    fg=COLOR_PRIMARY
)
titulo.pack(pady=15)

# Input container
input_frame = tk.Frame(ventana, bg=COLOR_BG)
input_frame.pack(pady=5)

entrada_tarea = tk.Entry(
    input_frame,
    font=("Segoe UI", 12),
    bd=0,
    width=22
)
entrada_tarea.grid(row=0, column=0, padx=5, ipady=6)

# Date Picker
calendario = DateEntry(
    input_frame,
    width=12,
    background=COLOR_ACCENT,
    foreground="white",
    borderwidth=0,
    date_pattern="yyyy-mm-dd"
)
calendario.grid(row=0, column=1, padx=5)

# Botón agregar
btn_agregar = tk.Label(
    ventana,
    text="Agregar tarea",
    bg=COLOR_LIGHT,
    fg="black",
    font=("Segoe UI", 11),
    padx=10,
    pady=6,
    cursor="hand2"
)
btn_agregar.pack(pady=10)

# Hover botón agregar
btn_agregar.bind("<Enter>", lambda e: btn_agregar.config(bg=COLOR_ACCENT, fg="white"))
btn_agregar.bind("<Leave>", lambda e: btn_agregar.config(bg=COLOR_LIGHT, fg="black"))
btn_agregar.bind("<Button-1>", lambda e: agregar_tarea())

# Lista
frame_tareas = tk.Frame(ventana, bg=COLOR_BG)
frame_tareas.pack(fill="both", expand=True, padx=10, pady=10)

ventana.mainloop()