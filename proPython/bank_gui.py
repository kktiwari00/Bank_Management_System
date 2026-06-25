import json
import random
import string
from pathlib import Path
import tkinter as tk
from tkinter import ttk, messagebox
from tkinter import font
import tkinter.font as tkFont

class Bank:
    database = 'data.json'
    data = []
    
    try:
        if Path(database).exists():
            with open(database) as fs:
                data = json.loads(fs.read())
        else:
            print("no such files exist")        
    except Exception as err:
        print(f"an execution occured as {err}")
    
    @classmethod
    def _update(cls):
        with open(cls.database,'w') as fs:
            fs.write(json.dumps(Bank.data))
    
    @classmethod
    def _accountgenerate(cls):
        alpha = random.choices(string.ascii_letters,k=3)
        num = random.choices(string.digits,k=3)
        spchar = random.choices("!@#$%^&*",k=1)
        id = alpha + num + spchar
        random.shuffle(id)
        return "".join(id)
            
    
    def Createaccount(self, name, age, email, pin):
        info = {
            "name": name,
            "age": age,
            "emai": email,
            "pin": pin,
            "accountNo.": Bank._accountgenerate(),
            "balence": 0
        }
        if info['age'] < 18 or len(str(info['pin'])) !=4:
            return False, "Age must be 18+ and PIN must be 4 digits"
        else:
            Bank.data.append(info)
            Bank._update()
            return True, f"Account Created!\nAccount No: {info['accountNo.']}\nPlease save your account number"
        
            
    def Depositmoney(self, accnumber, pin, amount):
        userdata = [i for i in Bank.data if i['accountNo.'] == accnumber and i ['pin'] == pin]
        
        if not userdata:
            return False, "Account not found or invalid PIN"
            
        if amount > 10000 or amount < 0:
            return False, "Deposit amount must be between 0 and 10000"
        else:
            userdata[0]['balence'] += amount
            Bank._update()
            return True, f"Successfully deposited: ₹{amount}\nNew Balance: ₹{userdata[0]['balence']}"
    
    def Withdrawmoney(self, accnumber, pin, amount):
        userdata = [i for i in Bank.data if i['accountNo.'] == accnumber and i ['pin'] == pin]
        
        if not userdata:
            return False, "Account not found or invalid PIN"
            
        if userdata[0]['balence'] < amount:
            return False, f"Insufficient balance. Current balance: ₹{userdata[0]['balence']}"
        else:
            userdata[0]['balence'] -= amount
            Bank._update()
            return True, f"Successfully withdrawn: ₹{amount}\nNew Balance: ₹{userdata[0]['balence']}"
    
    def Checkbalance(self, accnumber, pin):
        userdata = [i for i in Bank.data if i['accountNo.'] == accnumber and i ['pin'] == pin]
        if not userdata:
            return False, "Account not found or invalid PIN"
        else:
            return True, f"Account Balance: ₹{userdata[0]['balence']}"
    
    def Showdetails(self, accnumber, pin):
        userdata = [i for i in Bank.data if i['accountNo.'] == accnumber and i ['pin'] == pin]
        if not userdata:
            return False, "Account not found or invalid PIN"
        else:
            details_list = []
            for k, v in userdata[0].items():
                if k == 'balence':
                    details_list.append(f"{k}: ₹{v}")
                else:
                    details_list.append(f"{k}: {v}")
            details = "\n".join(details_list)
            return True, details
    
    def Updatedetails(self, accnumber, pin, name=None, email=None):
        userdata = [i for i in Bank.data if i['accountNo.'] == accnumber and i ['pin'] == pin]
        if not userdata:
            return False, "Account not found or invalid PIN"
        else:
            if name:
                userdata[0]['name'] = name
            if email:
                userdata[0]['emai'] = email
            Bank._update()
            return True, "Details updated successfully!"


class BankGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("💳 Modern Bank Application")
        self.root.geometry("600x600")
        self.root.resizable(True, True)  # Enable minimize and maximize
        self.root.minsize(400, 400)  # Minimum window size
        
        # Color scheme
        self.bg_color = "#1a1a2e"
        self.fg_color = "#ffffff"
        self.accent_color = "#00d4ff"
        self.button_color = "#0f3460"
        self.button_hover = "#00ff88"  # Bright green highlight
        self.success_color = "#00ff88"
        
        self.root.configure(bg=self.bg_color)
        
        self.bank = Bank()
        self.entry_fields = []
        self.show_main_menu()
    
    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()
    
    def create_header(self, title):
        header_frame = tk.Frame(self.root, bg=self.accent_color, height=60)
        header_frame.pack(fill=tk.X)
        
        title_font = tkFont.Font(family="Helvetica", size=20, weight="bold")
        title_label = tk.Label(header_frame, text=title, bg=self.accent_color, 
                              fg=self.bg_color, font=title_font, pady=10)
        title_label.pack()
    
    def create_button_with_hover(self, parent, text, command, width=20, bg=None):
        """Create button with prominent highlight on hover"""
        if bg is None:
            bg = self.button_color
        
        btn_font = tkFont.Font(family="Helvetica", size=11, weight="bold")
        button = tk.Button(parent, text=text, command=command, width=width,
                          bg=bg, fg=self.fg_color, font=btn_font, 
                          activebackground=self.button_hover, activeforeground=self.bg_color,
                          border=2, padx=10, pady=8, relief=tk.RAISED)
        
        # Store original background
        button.original_bg = bg
        
        # Hover effects
        def on_enter(event):
            button.config(cursor="hand2", bg=self.button_hover, fg=self.bg_color)
        
        def on_leave(event):
            button.config(cursor="arrow", bg=button.original_bg, fg=self.fg_color)
        
        button.bind("<Enter>", on_enter)
        button.bind("<Leave>", on_leave)
        
        return button
    
    def create_entry(self, parent, label_text, show=None, next_entry=None):
        """Create entry field with Enter key navigation"""
        frame = tk.Frame(parent, bg=self.bg_color)
        frame.pack(pady=10, padx=20, fill=tk.X)
        
        label = tk.Label(frame, text=label_text, bg=self.bg_color, fg=self.accent_color,
                        font=("Helvetica", 11, "bold"))
        label.pack(anchor=tk.W)
        
        entry = tk.Entry(frame, width=30, bg="#2a2a3e", fg=self.fg_color, 
                        insertbackground=self.accent_color, border=1, show=show,
                        font=("Helvetica", 11))
        entry.pack(fill=tk.X, ipady=5)
        
        return entry
    
    def show_main_menu(self):
        self.clear_window()
        self.create_header("💳 Bank Application")
        
        button_frame = tk.Frame(self.root, bg=self.bg_color)
        button_frame.pack(expand=True, pady=40)
        
        buttons = [
            ("✨ Create Account", self.show_create_account),
            ("💰 Deposit Money", self.show_deposit),
            ("🏧 Withdraw Money", self.show_withdraw),
            ("💵 Check Balance", self.show_check_balance),
            ("📋 Show Details", self.show_account_details),
            ("✏️ Update Details", self.show_update_details),
            ("🚪 Exit", self.root.quit)
        ]
        
        for text, command in buttons:
            btn_color = "#ff6b6b" if "Exit" in text else "#0f3460"
            btn = self.create_button_with_hover(button_frame, text, command, width=25, bg=btn_color)
            btn.pack(pady=8)
    
    def show_create_account(self):
        self.clear_window()
        self.create_header("✨ Create New Account")
        
        frame = tk.Frame(self.root, bg=self.bg_color)
        frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        self.entry_fields = []
        
        name_entry = self.create_entry(frame, "Full Name:")
        age_entry = self.create_entry(frame, "Age:")
        email_entry = self.create_entry(frame, "Email:")
        pin_entry = self.create_entry(frame, "PIN (4 digits):", show="*")
        
        # Link entries for Enter navigation
        name_entry.bind("<Return>", lambda e: age_entry.focus())
        age_entry.bind("<Return>", lambda e: email_entry.focus())
        email_entry.bind("<Return>", lambda e: pin_entry.focus())
        
        def create_account():
            try:
                name = name_entry.get()
                age = int(age_entry.get())
                email = email_entry.get()
                pin = int(pin_entry.get())
                
                if not all([name, email]):
                    messagebox.showerror("Error", "Please fill all fields")
                    return
                
                success, message = self.bank.Createaccount(name, age, email, pin)
                if success:
                    messagebox.showinfo("Success", message)
                    self.show_main_menu()
                else:
                    messagebox.showerror("Error", message)
            except ValueError:
                messagebox.showerror("Error", "Please enter valid values")
        
        # Bind Enter on last field to submit
        pin_entry.bind("<Return>", lambda e: create_account())
        
        button_frame = tk.Frame(frame, bg=self.bg_color)
        button_frame.pack(pady=20)
        
        self.create_button_with_hover(button_frame, "Create Account", create_account).pack(side=tk.LEFT, padx=5)
        self.create_button_with_hover(button_frame, "Back", self.show_main_menu, bg="#ff6b6b").pack(side=tk.LEFT, padx=5)
        
        name_entry.focus()
    
    def show_deposit(self):
        self.clear_window()
        self.create_header("💰 Deposit Money")
        
        frame = tk.Frame(self.root, bg=self.bg_color)
        frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        acc_entry = self.create_entry(frame, "Account Number:")
        pin_entry = self.create_entry(frame, "PIN:", show="*")
        amount_entry = self.create_entry(frame, "Amount to Deposit:")
        
        acc_entry.bind("<Return>", lambda e: pin_entry.focus())
        pin_entry.bind("<Return>", lambda e: amount_entry.focus())
        
        def deposit():
            try:
                accnumber = acc_entry.get()
                pin = int(pin_entry.get())
                amount = int(amount_entry.get())
                
                success, message = self.bank.Depositmoney(accnumber, pin, amount)
                if success:
                    messagebox.showinfo("Success", message)
                    self.show_main_menu()
                else:
                    messagebox.showerror("Error", message)
            except ValueError:
                messagebox.showerror("Error", "Please enter valid values")
        
        # Bind Enter on last field to submit
        amount_entry.bind("<Return>", lambda e: deposit())
        
        button_frame = tk.Frame(frame, bg=self.bg_color)
        button_frame.pack(pady=20)
        
        self.create_button_with_hover(button_frame, "Deposit", deposit).pack(side=tk.LEFT, padx=5)
        self.create_button_with_hover(button_frame, "Back", self.show_main_menu, bg="#ff6b6b").pack(side=tk.LEFT, padx=5)
        
        acc_entry.focus()
    
    def show_withdraw(self):
        self.clear_window()
        self.create_header("🏧 Withdraw Money")
        
        frame = tk.Frame(self.root, bg=self.bg_color)
        frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        acc_entry = self.create_entry(frame, "Account Number:")
        pin_entry = self.create_entry(frame, "PIN:", show="*")
        amount_entry = self.create_entry(frame, "Amount to Withdraw:")
        
        acc_entry.bind("<Return>", lambda e: pin_entry.focus())
        pin_entry.bind("<Return>", lambda e: amount_entry.focus())
        
        def withdraw():
            try:
                accnumber = acc_entry.get()
                pin = int(pin_entry.get())
                amount = int(amount_entry.get())
                
                success, message = self.bank.Withdrawmoney(accnumber, pin, amount)
                if success:
                    messagebox.showinfo("Success", message)
                    self.show_main_menu()
                else:
                    messagebox.showerror("Error", message)
            except ValueError:
                messagebox.showerror("Error", "Please enter valid values")
        
        # Bind Enter on last field to submit
        amount_entry.bind("<Return>", lambda e: withdraw())
        
        button_frame = tk.Frame(frame, bg=self.bg_color)
        button_frame.pack(pady=20)
        
        self.create_button_with_hover(button_frame, "Withdraw", withdraw).pack(side=tk.LEFT, padx=5)
        self.create_button_with_hover(button_frame, "Back", self.show_main_menu, bg="#ff6b6b").pack(side=tk.LEFT, padx=5)
        
        acc_entry.focus()
    
    def show_check_balance(self):
        self.clear_window()
        self.create_header("💵 Check Balance")
        
        frame = tk.Frame(self.root, bg=self.bg_color)
        frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        acc_entry = self.create_entry(frame, "Account Number:")
        pin_entry = self.create_entry(frame, "PIN:", show="*")
        
        acc_entry.bind("<Return>", lambda e: pin_entry.focus())
        
        def check_balance():
            try:
                accnumber = acc_entry.get()
                pin = int(pin_entry.get())
                
                success, message = self.bank.Checkbalance(accnumber, pin)
                if success:
                    messagebox.showinfo("Balance", message)
                    self.show_main_menu()
                else:
                    messagebox.showerror("Error", message)
            except ValueError:
                messagebox.showerror("Error", "Please enter valid PIN")
        
        # Bind Enter on last field to submit
        pin_entry.bind("<Return>", lambda e: check_balance())
        
        button_frame = tk.Frame(frame, bg=self.bg_color)
        button_frame.pack(pady=20)
        
        self.create_button_with_hover(button_frame, "Check Balance", check_balance).pack(side=tk.LEFT, padx=5)
        self.create_button_with_hover(button_frame, "Back", self.show_main_menu, bg="#ff6b6b").pack(side=tk.LEFT, padx=5)
        
        acc_entry.focus()
        
        button_frame = tk.Frame(frame, bg=self.bg_color)
        button_frame.pack(pady=20)
        
        self.create_button_with_hover(button_frame, "Check Balance", check_balance).pack(side=tk.LEFT, padx=5)
        self.create_button_with_hover(button_frame, "Back", self.show_main_menu, bg="#ff6b6b").pack(side=tk.LEFT, padx=5)
        
        acc_entry.focus()
    
    def show_account_details(self):
        self.clear_window()
        self.create_header("📋 Account Details")
        
        frame = tk.Frame(self.root, bg=self.bg_color)
        frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        acc_entry = self.create_entry(frame, "Account Number:")
        pin_entry = self.create_entry(frame, "PIN:", show="*")
        
        acc_entry.bind("<Return>", lambda e: pin_entry.focus())
        
        def show_details():
            try:
                accnumber = acc_entry.get()
                pin = int(pin_entry.get())
                
                success, message = self.bank.Showdetails(accnumber, pin)
                if success:
                    # Create a larger dialog window for details
                    detail_window = tk.Toplevel(self.root)
                    detail_window.title("📋 Your Account Information")
                    detail_window.geometry("500x400")
                    detail_window.configure(bg=self.bg_color)
                    
                    # Header
                    header = tk.Frame(detail_window, bg=self.accent_color, height=50)
                    header.pack(fill=tk.X)
                    header_label = tk.Label(header, text="Account Details", bg=self.accent_color, 
                                           fg=self.bg_color, font=("Helvetica", 14, "bold"), pady=10)
                    header_label.pack()
                    
                    # Details text
                    text_frame = tk.Frame(detail_window, bg=self.bg_color)
                    text_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
                    
                    detail_text = tk.Text(text_frame, bg="#2a2a3e", fg=self.accent_color, 
                                         font=("Helvetica", 13, "bold"), height=12, width=40, 
                                         relief=tk.FLAT, padx=15, pady=15)
                    detail_text.pack(fill=tk.BOTH, expand=True)
                    detail_text.insert(1.0, message)
                    detail_text.config(state=tk.DISABLED)
                    
                    # Close button
                    btn_frame = tk.Frame(detail_window, bg=self.bg_color)
                    btn_frame.pack(pady=15)
                    self.create_button_with_hover(btn_frame, "Close", lambda: detail_window.destroy()).pack()
                    
                    self.show_main_menu()
                else:
                    messagebox.showerror("Error", message)
            except ValueError:
                messagebox.showerror("Error", "Please enter valid PIN")
        
        # Bind Enter on last field to submit
        pin_entry.bind("<Return>", lambda e: show_details())
        
        button_frame = tk.Frame(frame, bg=self.bg_color)
        button_frame.pack(pady=20)
        
        self.create_button_with_hover(button_frame, "Show Details", show_details).pack(side=tk.LEFT, padx=5)
        self.create_button_with_hover(button_frame, "Back", self.show_main_menu, bg="#ff6b6b").pack(side=tk.LEFT, padx=5)
        
        acc_entry.focus()
    
    def show_update_details(self):
        self.clear_window()
        self.create_header("✏️ Update Account Details")
        
        frame = tk.Frame(self.root, bg=self.bg_color)
        frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        acc_entry = self.create_entry(frame, "Account Number:")
        pin_entry = self.create_entry(frame, "PIN:", show="*")
        name_entry = self.create_entry(frame, "New Name (leave blank to skip):")
        email_entry = self.create_entry(frame, "New Email (leave blank to skip):")
        
        acc_entry.bind("<Return>", lambda e: pin_entry.focus())
        pin_entry.bind("<Return>", lambda e: name_entry.focus())
        name_entry.bind("<Return>", lambda e: email_entry.focus())
        
        def update_details():
            try:
                accnumber = acc_entry.get()
                pin = int(pin_entry.get())
                name = name_entry.get() if name_entry.get() else None
                email = email_entry.get() if email_entry.get() else None
                
                success, message = self.bank.Updatedetails(accnumber, pin, name, email)
                if success:
                    messagebox.showinfo("Success", message)
                    self.show_main_menu()
                else:
                    messagebox.showerror("Error", message)
            except ValueError:
                messagebox.showerror("Error", "Please enter valid values")
        
        # Bind Enter on last field to submit
        email_entry.bind("<Return>", lambda e: update_details())
        
        button_frame = tk.Frame(frame, bg=self.bg_color)
        button_frame.pack(pady=20)
        
        self.create_button_with_hover(button_frame, "Update", update_details).pack(side=tk.LEFT, padx=5)
        self.create_button_with_hover(button_frame, "Back", self.show_main_menu, bg="#ff6b6b").pack(side=tk.LEFT, padx=5)
        
        acc_entry.focus()


if __name__ == "__main__":
    root = tk.Tk()
    gui = BankGUI(root)
    root.mainloop()
