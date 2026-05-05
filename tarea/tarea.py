import tkinter as tk
from deep_translator import GoogleTranslator  #pip install deep-translator
class Diccionario(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Diccionario Español-Aleman")
        self.geometry("600x400+0+0")
        self.minsize(600, 400)
        self.configure(bg="skyblue")

        titulo= tk.Label(self,text="Diccionario Aleman-Español")
        titulo.config(bg="lightpink", font=("Arial",20,"bold"))
        titulo.pack()

        self.subtitulo1=tk.Label(self,text="Texto a traducir")
        self.subtitulo1.config(bg="lightpink", font=("Arial",20,"bold"),justify="left")
        self.subtitulo1.place(x=0,y=50)

        self.subtitulo2=tk.Label(self,text="Texto traducido")
        self.subtitulo2.config(bg="lightpink", font=("Arial",20,"bold"),justify="left")
        self.subtitulo2.place(x=0,y=230)

        self.entrada = tk.Entry(self,font=("Arial", 14))
        self.entrada.place(x=230, y=55, width=250, height=30)

        self.boton1 = tk.Button(self, text="Traducir Español->Aleman",font=("Arial", 14), command=self.traducir_e_a)
        self.boton1.place(x=0,y=100)
        
        self.boton2 = tk.Button(self, text="Traducir Aleman->Español",font=("Arial", 14), command=self.traducir_a_e)
        self.boton2.place(x=0,y=160)

        self.resultado = tk.Label(self, text="",font=("Arial", 14))
        self.resultado.place(x=0,y=270)

        imagen = tk.PhotoImage(file="alemania.png")
        imagen = imagen.subsample(4, 4)

        label_img = tk.Label(self, image=imagen)
        label_img.image = imagen
        label_img.place(x=240, y=90)

        imagen = tk.PhotoImage(file="colombia.png")
        imagen = imagen.subsample(4, 4)

        label_img = tk.Label(self, image=imagen)
        label_img.image = imagen
        label_img.place(x=240, y=150)

    def traducir_e_a(self):
        texto = self.entrada.get()
        traduccion = GoogleTranslator(source='es', target='de').translate(texto)
        self.resultado.config(text=traduccion)
    def traducir_a_e(self):
        texto = self.entrada.get()
        traduccion = GoogleTranslator(source='de', target='es').translate(texto)
        self.resultado.config(text=traduccion)

Diccionario().mainloop()