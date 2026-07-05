import tkinter as tk

class Calculadora:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculadora")
        self.root.resizable(False, False)

        self.expression= ""

        self.pantalla = tk.Entry(root, font=("Arial", 20), bd=10, relief=tk.RIDGE,
                                 justify="right", state="readonly")
        self.pantalla.grid(row=0, column=0, columnspan=4, padx=5, pady=5, ipady=10)

        self.actualizar_pantalla()

        botones = [
            ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("/", 1, 3),
            ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("*", 2, 3),
            ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("-", 3, 3),
            ("0", 4, 0), (".", 4, 1), ("C", 4, 2), ("+", 4, 3),
        ]

        for texto, fila, col in botones:
            btn = tk.Button(root, text=texto, font=("Arial", 14), width=5, height=2,
                            command=lambda t=texto: self.click(t))
            btn.grid(row=fila, column=col, padx=2, pady=2)
            
        btn_igual =tk.Button(root, text="=", font=("Arial", 14), width=11, height=2,
                             bg="lightblue", command=self.calcular)
        btn_igual.grid(row=5, column=0, columnspan=2, padx=2, pady=2)

        btn_borrar = tk.Button(root, text="⌫", font=("Arial", 14), width=11, height=2,
                               command=self.borrar)
        btn_borrar.grid(row=5, column=2, columnspan=2, padx=2, pady=2)

    def actualizar_pantalla(self):
        self.pantalla.config(state="normal")
        self.pantalla.delete(0, tk.END)
        self.pantalla.insert(0, self.expression)
        self.pantalla.config(state="readonly")

    def click(self, valor):
        if valor == "C":
            self.expression = ""
        elif valor == "." and "." in self.expression.split()[-1] if self.expression else False:
            return 
        else:
            self.expression += valor
        self.actualizar_pantalla()
    
    def calcular(self):
        try:
            resultado = eval(self.expression)
            self.expression = str(resultado)
        except Exception:
            self.expression = "Error"
        self.actualizar_pantalla()

    def borrar(self):
        self.expression = self.expression[:-1]
        self.actualizar_pantalla()



if __name__ == "__main__":
    root = tk.Tk()
    app = Calculadora(root)
    root.mainloop()