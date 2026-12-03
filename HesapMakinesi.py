import tkinter as tk
from tkinter import ttk, messagebox
import math

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Hesap Makinesi")
        self.root.geometry("400x600")
        self.root.resizable(False, False)
        self.root.configure(bg="#f0f0f0")
        
        # Değişkenler
        self.current_number = ""
        self.first_number = 0
        self.operation = ""
        self.should_reset = False
        
        # Ana ekran
        self.display_var = tk.StringVar()
        self.display_var.set("0")
        
        self.create_widgets()
        
    def create_widgets(self):
        # Ana frame
        main_frame = tk.Frame(self.root, bg="#f0f0f0")
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Ekran
        display_frame = tk.Frame(main_frame, bg="#ffffff", relief=tk.RAISED, bd=2)
        display_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.display = tk.Label(
            display_frame,
            textvariable=self.display_var,
            font=("Arial", 24, "bold"),
            bg="#ffffff",
            fg="#333333",
            anchor="e",
            padx=10,
            pady=10
        )
        self.display.pack(fill=tk.BOTH)
        
        # Butonlar için frame
        buttons_frame = tk.Frame(main_frame, bg="#f0f0f0")
        buttons_frame.pack(fill=tk.BOTH, expand=True)
        
        # Buton düzeni
        buttons = [
            ("C", 0, 0, "#ff6b6b", "#ffffff"),
            ("±", 0, 1, "#4ecdc4", "#ffffff"),
            ("%", 0, 2, "#4ecdc4", "#ffffff"),
            ("÷", 0, 3, "#ffa726", "#ffffff"),
            
            ("7", 1, 0, "#ffffff", "#333333"),
            ("8", 1, 1, "#ffffff", "#333333"),
            ("9", 1, 2, "#ffffff", "#333333"),
            ("×", 1, 3, "#ffa726", "#ffffff"),
            
            ("4", 2, 0, "#ffffff", "#333333"),
            ("5", 2, 1, "#ffffff", "#333333"),
            ("6", 2, 2, "#ffffff", "#333333"),
            ("-", 2, 3, "#ffa726", "#ffffff"),
            
            ("1", 3, 0, "#ffffff", "#333333"),
            ("2", 3, 1, "#ffffff", "#333333"),
            ("3", 3, 2, "#ffffff", "#333333"),
            ("+", 3, 3, "#ffa726", "#ffffff"),
            
            ("0", 4, 0, "#ffffff", "#333333", 2),
            (".", 4, 2, "#ffffff", "#333333"),
            ("=", 4, 3, "#ffa726", "#ffffff")
        ]
        
        # Grid yapılandırması
        for i in range(5):
            buttons_frame.grid_rowconfigure(i, weight=1)
        for i in range(4):
            buttons_frame.grid_columnconfigure(i, weight=1)
        
        # Butonları oluştur
        for button_info in buttons:
            text = button_info[0]
            row = button_info[1]
            col = button_info[2]
            bg_color = button_info[3]
            fg_color = button_info[4]
            colspan = button_info[5] if len(button_info) > 5 else 1
            
            button = tk.Button(
                buttons_frame,
                text=text,
                font=("Arial", 16, "bold"),
                bg=bg_color,
                fg=fg_color,
                relief=tk.RAISED,
                bd=2,
                command=lambda t=text: self.button_click(t)
            )
            button.grid(row=row, column=col, columnspan=colspan, sticky="nsew", padx=2, pady=2)
            
            # Hover efektleri
            button.bind("<Enter>", lambda e, btn=button: btn.configure(bg=self.lighten_color(bg_color)))
            button.bind("<Leave>", lambda e, btn=button, color=bg_color: btn.configure(bg=color))
    
    def lighten_color(self, color):
        """Rengi biraz açık yapar"""
        if color == "#ffffff":
            return "#f0f0f0"
        elif color == "#ffa726":
            return "#ffb74d"
        elif color == "#4ecdc4":
            return "#80cbc4"
        elif color == "#ff6b6b":
            return "#ef5350"
        return color
    
    def button_click(self, value):
        """Buton tıklama işlemleri"""
        if value.isdigit() or value == ".":
            self.handle_number(value)
        elif value in ["+", "-", "×", "÷"]:
            self.handle_operator(value)
        elif value == "=":
            self.calculate()
        elif value == "C":
            self.clear()
        elif value == "±":
            self.toggle_sign()
        elif value == "%":
            self.percentage()
    
    def handle_number(self, number):
        """Sayı girişi"""
        if self.should_reset:
            self.current_number = ""
            self.should_reset = False
        
        if number == "." and "." in self.current_number:
            return
        
        if number == "." and self.current_number == "":
            self.current_number = "0"
        
        self.current_number += number
        self.update_display()
    
    def handle_operator(self, operator):
        """Operatör işlemleri"""
        if self.current_number:
            if self.operation and not self.should_reset:
                self.calculate()
            
            self.first_number = float(self.current_number)
            self.operation = operator
            self.should_reset = True
        elif self.operation and self.should_reset:
            self.operation = operator
    
    def calculate(self):
        """Hesaplama işlemi"""
        if not self.current_number or not self.operation:
            return
        
        second_number = float(self.current_number)
        result = 0
        
        try:
            if self.operation == "+":
                result = self.first_number + second_number
            elif self.operation == "-":
                result = self.first_number - second_number
            elif self.operation == "×":
                result = self.first_number * second_number
            elif self.operation == "÷":
                if second_number == 0:
                    messagebox.showerror("Hata", "Sıfıra bölme hatası!")
                    self.clear()
                    return
                result = self.first_number / second_number
            
            # Sonucu ekranda göster
            if result.is_integer():
                self.current_number = str(int(result))
            else:
                self.current_number = str(result)
            
            self.update_display()
            self.operation = ""
            self.should_reset = True
            
        except Exception as e:
            messagebox.showerror("Hata", f"Hesaplama hatası: {str(e)}")
            self.clear()
    
    def clear(self):
        """Temizleme işlemi"""
        self.current_number = ""
        self.first_number = 0
        self.operation = ""
        self.should_reset = False
        self.display_var.set("0")
    
    def toggle_sign(self):
        """İşaret değiştirme"""
        if self.current_number:
            if self.current_number.startswith("-"):
                self.current_number = self.current_number[1:]
            else:
                self.current_number = "-" + self.current_number
            self.update_display()
    
    def percentage(self):
        """Yüzde hesaplama"""
        if self.current_number:
            number = float(self.current_number)
            result = number / 100
            if result.is_integer():
                self.current_number = str(int(result))
            else:
                self.current_number = str(result)
            self.update_display()
    
    def update_display(self):
        """Ekranı güncelle"""
        if self.current_number:
            self.display_var.set(self.current_number)
        else:
            self.display_var.set("0")

def main():
    root = tk.Tk()
    app = Calculator(root)
    root.mainloop()

if __name__ == "__main__":
    main()
