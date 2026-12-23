import customtkinter

class App(customtkinter.CTk):
    def __init__(self):
        super().__init__()

        self.title("калькулятор")
        self.geometry("370x520")
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        self.entry = None
        self.buttons_frame = None
        self.build()

    def build(self):
        self.entry = customtkinter.CTkEntry(self, justify="right")
        self.entry.grid(row=0, column=0, padx=20, pady=20, sticky="ew")

        self.buttons_frame = customtkinter.CTkFrame(self)
        self.buttons_frame.grid(row=1, column=0, padx=20, pady=(0, 20), sticky="nsew")

        buttons = [
            ("7", 0, 0), ("8", 0, 1), ("9", 0, 2), ("/", 0, 3),
            ("4", 1, 0), ("5", 1, 1), ("6", 1, 2), ("*", 1, 3),
            ("1", 2, 0), ("2", 2, 1), ("3", 2, 2), ("-", 2, 3),
            ("0", 3, 0), (".", 3, 1), ("C", 3, 2), ("+", 3, 3),
        ]

        for text, row, col in buttons:
            self.buttons_frame.grid_columnconfigure(col, weight=1)
            self.buttons_frame.grid_rowconfigure(row, weight=1)
            if text == "C":
                box = customtkinter.CTkButton(self.buttons_frame, text = text, command = self.clear)
            else:
                box = customtkinter.CTkButton(self.buttons_frame, text = text, command=lambda t=text:
            self.append(t))
            box.grid(row=row, column=col, padx=5, pady=5, sticky="nsew")

        equality = customtkinter.CTkButton(self.buttons_frame, text="=", command = self.calculate)
        equality.grid(row=4, column=0,columnspan=4, padx=5, pady=5, sticky="ew")

    def append(self,value):
        self.entry.insert("end",value)
        
    def clear(self):
        self.entry.delete(0,"end")

    def calculate(self):
            result = eval(self.entry.get())
            self.clear()
            self.entry.insert(0,str(result))

app = App()
app.mainloop()