import customtkinter as ctk
import requests

API = "http://127.0.0.1:8000"

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Nueva Venta")
app.geometry("600x500")

titulo = ctk.CTkLabel(app, text="Nueva Venta", font=("Arial", 24, "bold"))
titulo.pack(pady=15)

# --- REQUERIMIENTO A: BUSCAR CLIENTE ---
titulo_cliente = ctk.CTkLabel(app, text="Buscar cliente por email:", font=("Arial", 14, "bold"))
titulo_cliente.pack(pady=(5, 0), anchor="w", padx=20)

frame_buscar_cliente = ctk.CTkFrame(app, fg_color="transparent")
frame_buscar_cliente.pack(pady=5, padx=20, fill="x")

entrada_email = ctk.CTkEntry(frame_buscar_cliente, placeholder_text="Email del cliente")
entrada_email.pack(side="left", fill="x", expand=True, padx=(0, 10))

label_cliente = ctk.CTkLabel(app, text="", text_color="green", font=("Arial", 13, "bold"))
label_cliente.pack(pady=5)

def buscar_cliente():
    try:
        email_buscado = entrada_email.get().lower().strip()
        r = requests.get(f"{API}/clientes")
        clientes = r.json()
        encontrado = None
        for c in clientes:
            if c["email"].lower() == email_buscado:
                encontrado = c
                break
        if encontrado:
            label_cliente.configure(text=f"✓ Cliente: #{encontrado['id']} {encontrado['nombre']} ({encontrado['telefono']})")
        else:
            label_cliente.configure(text="Cliente no encontrado")
    except:
        label_cliente.configure(text="¿Está corriendo el servidor?")

boton_buscar_cliente = ctk.CTkButton(frame_buscar_cliente, text="Buscar", command=buscar_cliente, width=90)
boton_buscar_cliente.pack(side="right")

# --- REQUERIMIENTO B: BUSCAR PRODUCTO ---
titulo_buscar = ctk.CTkLabel(app, text="Buscar producto:", font=("Arial", 14, "bold"))
titulo_buscar.pack(pady=(15, 0), anchor="w", padx=20)

frame_buscar = ctk.CTkFrame(app, fg_color="transparent")
frame_buscar.pack(pady=5, padx=20, fill="x")

entrada_buscar = ctk.CTkEntry(frame_buscar, placeholder_text="Ej: notebook, mouse,...")
entrada_buscar.pack(side="left", fill="x", expand=True, padx=(0, 10))

label_mensaje = ctk.CTkLabel(app, text="", text_color="lightblue", font=("Arial", 13, "bold"))
label_mensaje.pack(pady=5)

frame_resultados = ctk.CTkScrollableFrame(app, height=120)
frame_resultados.pack(pady=5, padx=20, fill="x")

label_seleccionado = ctk.CTkLabel(app, text="", text_color="green", font=("Arial", 13, "bold"))
label_seleccionado.pack(pady=5)

producto_seleccionado = None

def seleccionar(producto):
    global producto_seleccionado
    producto_seleccionado = producto
    label_seleccionado.configure(text=f"✓ Seleccionado: #{producto['id']} {producto['nombre']} | ${producto['precio']:.2f} (Stock: {producto['stock']})")

def buscar():
    for w in frame_resultados.winfo_children():
        w.destroy()
    try:
        texto_busqueda = entrada_buscar.get().lower().strip()
        r = requests.get(f"{API}/productos")
        productos = r.json()
        encontrados = [p for p in productos if texto_busqueda in p["nombre"].lower()]

        if not encontrados:
            label_mensaje.configure(text="No se encontraron productos.")
            return

        if len(encontrados) == 1:
            label_mensaje.configure(text="Se encontró 1 producto.")
            seleccionar(encontrados[0])
        else:
            label_mensaje.configure(text=f"Se encontraron {len(encontrados)} productos. Elegí uno:")

        for p in encontrados:
            texto = f"#{p['id']} {p['nombre']} (${p['precio']:.2f}) [Stock: {p['stock']}]"
            btn = ctk.CTkButton(frame_resultados, text=texto, fg_color="transparent", text_color="white", anchor="w", command=lambda prod=p: seleccionar(prod))
            btn.pack(pady=3, fill="x")
    except:
        label_mensaje.configure(text="¿Está corriendo el servidor?")

boton_buscar = ctk.CTkButton(frame_buscar, text="Buscar", command=buscar, width=90)
boton_buscar.pack(side="right")

app.mainloop()