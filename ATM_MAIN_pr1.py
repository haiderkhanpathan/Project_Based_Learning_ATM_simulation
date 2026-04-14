import tkinter as tk
from tkinter import messagebox
import math

# ===============================
# ATM Simulator GUI
# ===============================

class ATMMachine:
    def __init__(self, root):
        self.root = root
        self.root.title("ATM Machine - InsureCare Bank")
        self.root.geometry("550x600")
        self.root.resizable(False, False)
        
        # Initial Balance
        self.balance = 10000.00
        
        # ATM Colors
        self.bg_color = "#1D313D"
        self.screen_color = "#4E5464"
        self.btn_color = "#0d4252"
        self.btn_hover = "#1b2f44"
        self.accent_color = "#D7D7D8"
        self.text_color = "#bed7dd"
        self.green_color = "#9FADAA"
        
        # Configure root
        self.root.configure(bg=self.bg_color)
        
        # Create ATM Frame
        self.atm_frame = tk.Frame(self.root, bg=self.bg_color, bd=2, relief="raised")
        self.atm_frame.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
        
        # Build ATM Components
        self.create_top_header()
        self.create_screen()
        self.create_keypad()
        
    def create_top_header(self):
        """Create ATM header with bank name"""
        header = tk.Frame(self.atm_frame, bg=self.bg_color, height=60)
        header.pack(fill=tk.X, padx=10, pady=(5, 5))
        
        # Bank Logo
        logo_label = tk.Label(header, text="🏦", font=("Arial", 28), bg=self.bg_color)
        logo_label.pack(side=tk.LEFT)
        
        # Bank Name
        bank_name = tk.Label(header, text="INSURECARE BANK", 
                           font=("Arial", 16, "bold"), 
                           bg=self.bg_color, fg=self.accent_color)
        bank_name.pack(side=tk.LEFT, padx=10)
        
        # ATM Location
        location = tk.Label(header, text="ATM-001 | Main Branch", 
                          font=("Arial", 8), bg=self.bg_color, fg="#666")
        location.pack(side=tk.RIGHT, pady=15)
        
    def create_screen(self):
        """Create ATM screen"""
        screen_frame = tk.Frame(self.atm_frame, bg=self.screen_color, bd=3, relief="sunken")
        screen_frame.pack(padx=10, pady=5, fill=tk.X)
        
        # Screen content
        self.screen_label = tk.Label(screen_frame, text="WELCOME", 
                                   font=("Arial", 10, "bold"),
                                   bg=self.screen_color, fg=self.green_color,
                                   height=7, width=20, wraplength=320)
        self.screen_label.pack(pady=5, padx=5)
        
    def create_keypad(self):
        """Create ATM keypad"""
        keypad_frame = tk.Frame(self.atm_frame, bg=self.bg_color)
        keypad_frame.pack(padx=10, pady=5)
        
        # Buttons layout
        buttons = [
            ("1", "2", "3"),
            ("4", "5", "6"),
            ("7", "8", "9"),
            ("C", "0", "OK")
        ]
        
        # Button colors
        btn_config = {
            "bg": self.btn_color,
            "fg": self.text_color,
            "font": ("Arial", 15, "bold"),
            "width": 10,
            "height": 2,
            "bd": 0,
            "cursor": "hand2",
            "activebackground": self.accent_color,
            "activeforeground": "white"
        }
        
        # Action buttons (special functions)
        actions = [
            ("💰 BALANCE", self.check_balance),
            ("📥 DEPOSIT", self.deposit),
            ("📤 WITHDRAW", self.withdraw),
            ("🚪 EXIT", self.exit_atm)
        ]
        
        # Create action buttons row
        action_frame = tk.Frame(keypad_frame, bg=self.bg_color)
        action_frame.pack(pady=(0, 15))
        
        for text, cmd in actions:
            btn = tk.Button(action_frame, text=text, font=("Arial", 10, "bold"),
                          bg=self.btn_color, fg="white", width=13, height=2,
                          bd=0, cursor="hand2", command=cmd,
                          activebackground=self.accent_color)
            btn.pack(side=tk.LEFT, padx=5)
        
        # Create numeric keypad
        for row in buttons:
            row_frame = tk.Frame(keypad_frame, bg=self.bg_color)
            row_frame.pack(pady=4)
            
            for key in row:
                if key == "C":
                    btn = tk.Button(row_frame, text="C", 
                                  bg="#c0392b", fg="white",
                                  font=("Arial", 18, "bold"),
                                  width=4, height=2, bd=0, cursor="hand2",
                                  command=self.clear_screen)
                elif key == "OK":
                    btn = tk.Button(row_frame, text="✓", 
                                  bg=self.green_color, fg="white",
                                  font=("Arial", 18, "bold"),
                                  width=4, height=2, bd=0, cursor="hand2",
                                  command=self.process_ok)
                else:
                    btn = tk.Button(row_frame, text=key, **btn_config)
                
                btn.pack(side=tk.LEFT, padx=4)
                
                # Hover effects
                btn.bind("<Enter>", lambda e, b=btn: self.on_hover(b, True))
                btn.bind("<Leave>", lambda e, b=btn: self.on_hover(b, False))
        
    def on_hover(self, btn, entering):
        """Button hover effect"""
        if btn["text"] != "C" and btn["text"] != "✓":
            if entering:
                btn.config(bg=self.btn_hover)
            else:
                btn.config(bg=self.btn_color)
    
    def update_screen(self, text, color=None):
        """Update screen content"""
        if color is None:
            color = self.text_color
        self.screen_label.config(text=text, fg=color)
    
    def clear_screen(self):
        """Clear screen"""
        self.update_screen("WELCOME")
    
    def process_ok(self):
        """Process OK button - currently just shows welcome"""
        self.update_screen("SELECT AN OPTION\nFROM MENU BELOW")
    
    # ===============================
    # ATM Functions
    # ===============================
    
    def check_balance(self):
        """Check account balance"""
        self.update_screen(f"YOUR BALANCE IS\n\n💰 ₹{self.balance:,.2f}\n\nTHANK YOU!", 
                          self.green_color)
    
    def deposit(self):
        """Open deposit window"""
        deposit_win = tk.Toplevel(self.root)
        deposit_win.title("Deposit Money")
        deposit_win.geometry("350x300")
        deposit_win.resizable(False, False)
        deposit_win.configure(bg="#1a1a2e")
        
        # Make it modal
        deposit_win.transient(self.root)
        deposit_win.grab_set()
        
        # Title
        tk.Label(deposit_win, text="📥 DEPOSIT MONEY", 
                font=("Arial", 16, "bold"),
                bg="#1a1a2e", fg="#00d9a5").pack(pady=20)
        
        # Current Balance
        tk.Label(deposit_win, text=f"Current Balance: ₹{self.balance:,.2f}",
                font=("Arial", 11), bg="#1a1a2e", fg="#888").pack()
        
        # Amount Entry
        tk.Label(deposit_win, text="Enter Amount:",
                font=("Arial", 12), bg="#1a1a2e", fg="white").pack(pady=(20, 5))
        
        amount_entry = tk.Entry(deposit_win, font=("Arial", 18), 
                                justify="center", width=15)
        amount_entry.pack()
        
        # Quick Amount Buttons
        quick_frame = tk.Frame(deposit_win, bg="#1a1a2e")
        quick_frame.pack(pady=15)
        
        amounts = [100, 500, 1000, 2000, 5000, 10000]
        
        for amt in amounts:
            tk.Button(quick_frame, text=f"₹{amt}", 
                     font=("Arial", 9), bg="#0f3460", fg="white",
                     width=8, bd=0, cursor="hand2",
                     command=lambda a=amt: amount_entry.delete(0, tk.END) or amount_entry.insert(0, str(a))
                     ).pack(side=tk.LEFT, padx=3, pady=3)
        
        # Deposit Button
        def do_deposit():
            try:
                amount = float(amount_entry.get())
                if amount > 0:
                    self.balance += amount
                    messagebox.showinfo("Success", f"✅ ₹{amount:,.2f}\n\nDeposited Successfully!")
                    self.update_screen(f"DEPOSITED\n\n💰 ₹{amount:,.2f}\n\nNEW BALANCE\n₹{self.balance:,.2f}", 
                                     self.green_color)
                    deposit_win.destroy()
                else:
                    messagebox.showerror("Error", "Invalid Amount!")
            except ValueError:
                messagebox.showerror("Error", "Please enter valid number!")
        
        tk.Button(deposit_win, text="DEPOSIT", font=("Arial", 14, "bold"),
                 bg="#00d9a5", fg="white", width=15, height=2,
                 bd=0, cursor="hand2", command=do_deposit).pack(pady=20)
    
    def withdraw(self):
        """Open withdraw window"""
        withdraw_win = tk.Toplevel(self.root)
        withdraw_win.title("Withdraw Money")
        withdraw_win.geometry("350x350")
        withdraw_win.resizable(False, False)
        withdraw_win.configure(bg="#1a1a2e")
        
        # Make it modal
        withdraw_win.transient(self.root)
        withdraw_win.grab_set()
        
        # Title
        tk.Label(withdraw_win, text="📤 WITHDRAW MONEY", 
                font=("Arial", 16, "bold"),
                bg="#1a1a2e", fg="#f39c12").pack(pady=15)
        
        # Current Balance
        tk.Label(withdraw_win, text=f"Available Balance: ₹{self.balance:,.2f}",
                font=("Arial", 11), bg="#1a1a2e", fg="#00d9a5").pack()
        
        # Amount Entry
        tk.Label(withdraw_win, text="Enter Amount:",
                font=("Arial", 12), bg="#1a1a2e", fg="white").pack(pady=(15, 5))
        
        amount_entry = tk.Entry(withdraw_win, font=("Arial", 18), 
                                justify="center", width=15)
        amount_entry.pack()
        
        # Quick Amount Buttons
        quick_frame = tk.Frame(withdraw_win, bg="#1a1a2e")
        quick_frame.pack(pady=10)
        
        amounts = [100, 500, 1000, 2000, 5000, 10000]
        
        for amt in amounts:
            tk.Button(quick_frame, text=f"₹{amt}", 
                     font=("Arial", 9), bg="#0f3460", fg="white",
                     width=8, bd=0, cursor="hand2",
                     command=lambda a=amt: amount_entry.delete(0, tk.END) or amount_entry.insert(0, str(a))
                     ).pack(side=tk.LEFT, padx=3, pady=3)
        
        # Other Amount Entry
        tk.Label(withdraw_win, text="Or enter custom amount:",
                font=("Arial", 10), bg="#1a1a2e", fg="#888").pack(pady=(10, 0))
        
        # Withdraw Button
        def do_withdraw():
            try:
                amount = float(amount_entry.get())
                if amount <= 0:
                    messagebox.showerror("Error", "Invalid Amount!")
                elif amount > self.balance:
                    messagebox.showerror("Error", f"Insufficient Balance!\n\nAvailable: ₹{self.balance:,.2f}")
                else:
                    self.balance -= amount
                    messagebox.showinfo("Success", f"✅ ₹{amount:,.2f}\n\nWithdrawn Successfully!")
                    self.update_screen(f"WITHDRAWN\n\n💰 ₹{amount:,.2f}\n\nNEW BALANCE\n₹{self.balance:,.2f}", 
                                     "#f39c12")
                    withdraw_win.destroy()
            except ValueError:
                messagebox.showerror("Error", "Please enter valid number!")
        
        tk.Button(withdraw_win, text="WITHDRAW", font=("Arial", 14, "bold"),
                 bg="#f39c12", fg="white", width=15, height=2,
                 bd=0, cursor="hand2", command=do_withdraw).pack(pady=15)
        
        # Note
        tk.Label(withdraw_win, text="* ₹100 minimum withdrawal",
                font=("Arial", 8), bg="#1a1a2e", fg="#666").pack()
    
    def exit_atm(self):
        """Exit ATM"""
        self.update_screen("PLEASE TAKE\nYOUR CARD\n\nTHANK YOU\nFOR USING\nINSURECARE BANK", 
                          self.accent_color)
        
        # Show thank you message
        messagebox.showinfo("Goodbye", "Thank you for using InsureCare Bank ATM!\n\n👋 Have a nice day!")
        
        # Close application
        self.root.destroy()

# ===============================
# Main Program
# ===============================

if __name__ == "__main__":
    root = tk.Tk()
    
    # Center window on screen
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    x = (screen_width - 450) // 2
    y = (screen_height - 700) // 2
    root.geometry(f"450x700+{x}+{y}")
    
    app = ATMMachine(root)
    root.mainloop()