#frontend del sistema ECOPAZ

import tkinter as tk
from tkinter import ttk, messagebox
from tkinter import simpledialog
import backend

def RegistrarProducto():
    ID = entry_id.get()
    nombre = entry_nombre.get()
    categoria = entry_categoria.get()
    precio = entry_precio.get()

    if not ID or not nombre or not categoria or not precio:
        messagebox.showwarning("Campo vacio", "papu papu despierta, completa todos los campos >:(")
        return

    mensaje = backend.RegistrarProducto(ID, nombre, categoria, precio)
    messagebox.showinfo("Registro", mensaje)
    mostrar_productos()
    limpiar_campos()

def EditarProducto():
    ID = entry_id.get()
    nombre = entry_nombre.get()
    categoria = entry_categoria.get()
    precio = entry_precio.get()

    mensaje = backend.EditarProducto(ID, nombre, categoria, precio)
    messagebox.showinfo("Edición", mensaje)
    mostrar_productos()

def mostrar_productos():
    tabla.delete(*tabla.get_children())
    for ProductosDeECOPAZ in backend.ListaDeProductos():
        tabla.insert("", "end", values=(ProductosDeECOPAZ["ID"], ProductosDeECOPAZ["nombre"], ProductosDeECOPAZ["categoria"], ProductosDeECOPAZ["precio"]))

def Orden():
    entrada = simpledialog.askstring("Ingresar IDs", "Escribe los IDs de los productos separados por comas (ej: 1,2,3):")
    if not entrada:
        messagebox.showwarning("Sin datos", "No escribiste ningún ID.")
        return

    try:
        IDS = [int(x.strip()) for x in entrada.split(",") if x.strip().isdigit()]
    except ValueError:
        messagebox.showerror("Error", "Los IDs deben ser números enteros.")
        return

    orden_data, total = backend.Orden_backend(IDS)

    if isinstance(orden_data, str):
        messagebox.showerror("Error", orden_data)
        return

    factura_text.delete("1.0", tk.END)
    factura_text.insert(tk.END, "========= FACTURA =========\n")
    for ProductosDeECOPAZ in orden_data["productos"]:
        factura_text.insert(tk.END, f"{ProductosDeECOPAZ['nombre']}\n - ${ProductosDeECOPAZ['precio']}\n")
    factura_text.insert(tk.END, f"\nTotal: ${orden_data['total']:.2f}\n")
    factura_text.insert(tk.END, "===========================\n")


def limpiar_campos():
    entry_id.delete(0, tk.END)
    entry_nombre.delete(0, tk.END)
    entry_categoria.delete(0, tk.END)
    entry_precio.delete(0, tk.END)

ventana = tk.Tk()
ventana.title("Sistema de inventario la empresa Barranqueña ECOPAZ")
ventana.geometry("800x600")
ventana.config(bg="white")

frame_registro = tk.LabelFrame(ventana, text="registro de producto", bg="white", padx=10, pady=10)
frame_registro.pack(fill="x", padx=10, pady=10)

tk.Label(frame_registro, text="ID:").grid(row=0, column=0)
entry_id = tk.Entry(frame_registro)
entry_id.grid(row=0, column=1)

tk.Label(frame_registro, text="nombre:").grid(row=1, column=0)
entry_nombre = tk.Entry(frame_registro)
entry_nombre.grid(row=1, column=1)

tk.Label(frame_registro, text="categoría:").grid(row=2, column=0)
entry_categoria = tk.Entry(frame_registro)
entry_categoria.grid(row=2, column=1)

tk.Label(frame_registro, text="precio:").grid(row=3, column=0)
entry_precio = tk.Entry(frame_registro)
entry_precio.grid(row=3, column=1)

tk.Button(frame_registro, text="registrar", command=RegistrarProducto, bg="green", fg="white").grid(row=4, column=0, pady=5)
tk.Button(frame_registro, text="editar", command=EditarProducto, bg="blue", fg="white").grid(row=4, column=1, pady=5)

frame_tabla = tk.LabelFrame(ventana, text="inventario", bg="white", padx=10, pady=10)
frame_tabla.pack(fill="both", expand=True, padx=10, pady=10)

columnas = ("ID", "nombre", "categoría", "precio")
tabla = ttk.Treeview(frame_tabla, columns=columnas, show="headings")
for col in columnas:
    tabla.heading(col, text=col)
    tabla.column(col, width=150)
tabla.pack(fill="both", expand=True)

frame_factura = tk.LabelFrame(ventana, text="factura de Compra", bg="white", padx=10, pady=10)
frame_factura.pack(fill="both", expand=True, padx=10, pady=10)

tk.Button(frame_factura, text="crear orden", command=Orden, bg="orange", fg="white").pack(pady=5)
factura_text = tk.Text(frame_factura, height=10, width=60)
factura_text.pack()

mostrar_productos()
ventana.mainloop()