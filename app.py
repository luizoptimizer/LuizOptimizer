import customtkinter as ctk

ctk.set_appearance_mode("dark")

app = ctk.CTk()
app.geometry("500x400")

titulo = ctk.CTkLabel(
    app,
    text="LUIZ OPTIMIZER",
    font=("Arial", 24)
)

titulo.pack(pady=20)

btn = ctk.CTkButton(
    app,
    text="FPS BOOST"
)

btn.pack(pady=20)

app.mainloop()