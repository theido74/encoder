import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import webbrowser

# Copiez tout votre code existant ici (DIC, les fonctions, etc.)
TABLE = []
DIC = {
    "a": "f", "b": "g", "c": "h", "d": "i", "e": "j", "f": "k", "g": "l", "h": "m",
    "i": "n", "j": "o", "k": "p", "l": "q", "m": "r", "n": "s", "o": "t", "p": "u",
    "q": "v", "r": "w", "s": "x", "t": "y", "u": "z", "v": "a", "w": "b", "x": "c",
    "y": "d", "z": "e", " ": " "
}

def convertChar_Ascii():
    asci_table = {}
    for i in range(256):
        asci_table[chr(i)] = i
    return asci_table

table_ascii = convertChar_Ascii()

def search_ascii(char):
    for key, value in table_ascii.items():
        if char == key:
            return int(value)
    return None

def ascii_binaire(n):
    if not 0 <= n <= 255:
        return None
    binaire = ""
    for i in range(7, -1, -1):
        if n & (1 << i):
            binaire += '1'
        else:
            binaire += '0'
    return binaire

def ascii_hexa(n):
    if n == 0:
        return "00"
    chiffres = "0123456789ABCDEF"
    result = ''
    while n > 0:
        reste = n % 16
        result = chiffres[reste] + result
        n = n // 16
    return result.zfill(2)

def char_to_dic(char):
    return DIC.get(char, char)

def calcul_checkSum(message):
    total = 0
    for char in message.lower():
        ascii_code = search_ascii(char)
        if ascii_code is not None:
            total += ascii_code
    total = total % 256
    return total

def convertir_message(message):
    TABLE.clear()
    new_mess = ""
    for char in message.lower():
        if char in DIC:
            new_mess += DIC[char]
        else:
            new_mess += char
        ascii_code = search_ascii(char)
        if ascii_code is not None:
            binaire_code = ascii_binaire(ascii_code)
            hexa_code = ascii_hexa(ascii_code)
            TABLE.append([char, ascii_code, binaire_code, hexa_code])
    return new_mess

def decode_message(message):
    TABLE.clear()
    new_mess = ""
    reverse_dic = {v: k for k, v in DIC.items()}
    for char in message:
        if char in reverse_dic:
            new_mess += reverse_dic[char]
        else:
            new_mess += char
        ascii_code = search_ascii(char)
        if ascii_code is not None:
            binaire_code = ascii_binaire(ascii_code)
            hexa_code = ascii_hexa(ascii_code)
            TABLE.append([char, ascii_code, binaire_code, hexa_code])
    return new_mess

def ascii_message(message):
    ascii_mes = ""
    for char in message.lower():
        ascii_code = search_ascii(char)
        if ascii_code is not None:
            ascii_mes += f"{ascii_code} "
    return ascii_mes.strip()

def message_binaire(message):
    binnaire = ''
    for char in message.lower():
        ascii_code = search_ascii(char)
        if ascii_code is not None:
            char_bin = ascii_binaire(ascii_code)
            binnaire += char_bin + " "
    return binnaire.strip()

def message_hexa(message):
    hexa = ""
    for char in message.lower():
        ascii_code = search_ascii(char)
        if ascii_code is not None:
            char_hex = ascii_hexa(ascii_code)
            hexa += char_hex + " "
    return hexa.strip()

# Interface Tkinter
class CodeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Encodeur/Décodeur de Messages")
        self.root.geometry("900x700")
        self.root.configure(bg="#2c3e50")
        
        # Variables
        self.message_var = tk.StringVar()
        self.result_var = tk.StringVar()
        
        self.setup_ui()
    
    def setup_ui(self):
        # Header
        header_frame = tk.Frame(self.root, bg="#34495e", height=80)
        header_frame.pack(fill=tk.X, pady=(0, 20))
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(header_frame, text="🔒 Système de Codage Avancé", 
                              font=("Arial", 24, "bold"), fg="#ecf0f1", bg="#34495e")
        title_label.pack(expand=True)
        
        # Main container
        main_container = tk.Frame(self.root, bg="#2c3e50")
        main_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # Left panel - Input
        left_panel = tk.Frame(main_container, bg="#34495e", relief=tk.RAISED, bd=2)
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        tk.Label(left_panel, text="Entrez votre message:", 
                font=("Arial", 14, "bold"), fg="#ecf0f1", bg="#34495e").pack(anchor=tk.W, padx=20, pady=(20, 10))
        
        self.message_entry = scrolledtext.ScrolledText(left_panel, height=8, font=("Courier", 12),
                                                      bg="#ecf0f1", fg="#2c3e50", relief=tk.SUNKEN, bd=2)
        self.message_entry.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 20))
        
        # Buttons frame
        buttons_frame = tk.Frame(left_panel, bg="#34495e")
        buttons_frame.pack(fill=tk.X, padx=20, pady=(0, 20))
        
        button_configs = [
            ("Encoder avec Dictionnaire", self.encode_dict, "#3498db"),
            ("Décoder avec Dictionnaire", self.decode_dict, "#9b59b6"),
            ("Convertir en ASCII", self.encode_ascii, "#e74c3c"),
            ("Convertir en Binaire", self.encode_binary, "#2ecc71"),
            ("Convertir en Hexadécimal", self.encode_hex, "#f39c12"),
            ("Calculer Checksum", self.calculate_checksum, "#1abc9c"),
            ("Effacer Tout", self.clear_all, "#95a5a6")
        ]
        
        for text, command, color in button_configs:
            btn = tk.Button(buttons_frame, text=text, command=command,
                           font=("Arial", 10, "bold"), bg=color, fg="white",
                           relief=tk.RAISED, bd=2, padx=15, pady=8)
            btn.pack(side=tk.LEFT, padx=5, pady=5, fill=tk.X, expand=True)
        
        # Right panel - Output
        right_panel = tk.Frame(main_container, bg="#34495e", relief=tk.RAISED, bd=2)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        tk.Label(right_panel, text="Résultat:", 
                font=("Arial", 14, "bold"), fg="#ecf0f1", bg="#34495e").pack(anchor=tk.W, padx=20, pady=(20, 10))
        
        self.result_text = scrolledtext.ScrolledText(right_panel, height=15, font=("Courier", 11),
                                                    bg="#ecf0f1", fg="#2c3e50", relief=tk.SUNKEN, bd=2)
        self.result_text.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 20))
        
        # Table display
        table_frame = tk.Frame(right_panel, bg="#34495e")
        table_frame.pack(fill=tk.X, padx=20, pady=(0, 20))
        
        tk.Label(table_frame, text="Table de Conversion:", 
                font=("Arial", 12, "bold"), fg="#ecf0f1", bg="#34495e").pack(anchor=tk.W)
        
        # Create treeview for table display
        self.tree = ttk.Treeview(table_frame, columns=("Char", "ASCII", "Binaire", "Hex"), 
                                show="headings", height=5)
        
        # Define headings
        self.tree.heading("Char", text="Caractère")
        self.tree.heading("ASCII", text="ASCII")
        self.tree.heading("Binaire", text="Binaire")
        self.tree.heading("Hex", text="Hexadécimal")
        
        # Define columns
        self.tree.column("Char", width=80, anchor=tk.CENTER)
        self.tree.column("ASCII", width=80, anchor=tk.CENTER)
        self.tree.column("Binaire", width=120, anchor=tk.CENTER)
        self.tree.column("Hex", width=80, anchor=tk.CENTER)
        
        # Add scrollbar
        tree_scroll = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=tree_scroll.set)
        
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        tree_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Footer
        footer_frame = tk.Frame(self.root, bg="#34495e", height=40)
        footer_frame.pack(side=tk.BOTTOM, fill=tk.X)
        footer_frame.pack_propagate(False)
        
        tk.Label(footer_frame, text="Système de Codage © 2024", 
                font=("Arial", 10), fg="#bdc3c7", bg="#34495e").pack(pady=10)
    
    def get_message_from_entry(self):
        return self.message_entry.get("1.0", tk.END).strip()
    
    def show_result(self, title, result):
        self.result_text.delete("1.0", tk.END)
        self.result_text.insert("1.0", f"=== {title} ===\n\n")
        self.result_text.insert(tk.END, f"{result}\n")
        
        # Update table if TABLE has data
        if TABLE:
            self.update_table()
    
    def update_table(self):
        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Add new items
        for row in TABLE:
            self.tree.insert("", tk.END, values=row)
    
    def encode_dict(self):
        message = self.get_message_from_entry()
        if not message:
            messagebox.showwarning("Attention", "Veuillez entrer un message.")
            return
        
        result = convertir_message(message)
        self.show_result("Message Encodé (Dictionnaire)", result)
    
    def decode_dict(self):
        message = self.get_message_from_entry()
        if not message:
            messagebox.showwarning("Attention", "Veuillez entrer un message.")
            return
        
        result = decode_message(message)
        self.show_result("Message Décodé (Dictionnaire)", result)
    
    def encode_ascii(self):
        message = self.get_message_from_entry()
        if not message:
            messagebox.showwarning("Attention", "Veuillez entrer un message.")
            return
        
        convertir_message(message)  # To populate TABLE
        result = ascii_message(message)
        self.show_result("Message en ASCII", result)
    
    def encode_binary(self):
        message = self.get_message_from_entry()
        if not message:
            messagebox.showwarning("Attention", "Veuillez entrer un message.")
            return
        
        convertir_message(message)  # To populate TABLE
        result = message_binaire(message)
        self.show_result("Message en Binaire", result)
    
    def encode_hex(self):
        message = self.get_message_from_entry()
        if not message:
            messagebox.showwarning("Attention", "Veuillez entrer un message.")
            return
        
        convertir_message(message)  # To populate TABLE
        result = message_hexa(message)
        self.show_result("Message en Hexadécimal", result)
    
    def calculate_checksum(self):
        message = self.get_message_from_entry()
        if not message:
            messagebox.showwarning("Attention", "Veuillez entrer un message.")
            return
        
        checksum = calcul_checkSum(message)
        hex_checksum = ascii_hexa(checksum)
        result = f"Checksum (décimal): {checksum}\n"
        result += f"Checksum (hexadécimal): {hex_checksum}\n"
        result += f"Checksum (binaire): {ascii_binaire(checksum)}"
        
        self.show_result("Checksum Calculé", result)
    
    def clear_all(self):
        self.message_entry.delete("1.0", tk.END)
        self.result_text.delete("1.0", tk.END)
        for item in self.tree.get_children():
            self.tree.delete(item)
        TABLE.clear()

def main():
    root = tk.Tk()
    app = CodeApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()