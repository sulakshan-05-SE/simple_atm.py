# gui_atm.py
import tkinter as tk
from tkinter import messagebox, simpledialog

class ATM:
    def __init__(self, master):
        self.master = master
        self.master.title("Simple ATM Simulator")
        
        self.PIN = "1234"
        self.balance = 50000 
        
        self.login_screen()
    
    def login_screen(self):
        self.clear_screen()
        tk.Label(self.master, text="Enter your 4-digit PIN:", font=("Arial", 14)).pack(pady=10)
        self.pin_entry = tk.Entry(self.master, show="*", font=("Arial", 14))
        self.pin_entry.pack(pady=5)
        tk.Button(self.master, text="Login", command=self.validate_pin, font=("Arial", 12)).pack(pady=10)
    
    def validate_pin(self):
        entered_pin = self.pin_entry.get()
        if entered_pin == self.PIN:
            self.menu_screen()
        else:
            messagebox.showerror("Error", "Incorrect PIN")
    
    def menu_screen(self):
        self.clear_screen()
        tk.Label(self.master, text="ATM Menu", font=("Arial", 16, "bold")).pack(pady=10)
        tk.Button(self.master, text="Check Balance", command=self.check_balance, width=20).pack(pady=5)
        tk.Button(self.master, text="Deposit Funds", command=self.deposit_funds, width=20).pack(pady=5)
        tk.Button(self.master, text="Withdraw Funds", command=self.withdraw_funds, width=20).pack(pady=5)
        tk.Button(self.master, text="Change PIN", command=self.change_pin, width=20).pack(pady=5)
        tk.Button(self.master, text="Exit", command=self.master.quit, width=20).pack(pady=5)
    
    def check_balance(self):
        messagebox.showinfo("Balance", f"Your current balance is: LKR {self.balance}")
      
    def deposit_funds(self):
        amount = simpledialog.askfloat("Deposit", "Enter amount to deposit (LKR):")
        if amount and amount > 0:
            self.balance += amount
            messagebox.showinfo("Success", f"Deposited LKR {amount}. New balance: LKR {self.balance}")
        else:
            messagebox.showerror("Error", "Invalid amount.")
    
    def withdraw_funds(self):
        amount = simpledialog.askfloat("Withdraw", "Enter amount to withdraw (LKR):")
        if amount and 0 < amount <= self.balance:
            self.balance -= amount
            messagebox.showinfo("Success", f"Withdrew LKR {amount}. New balance: LKR {self.balance}")
        else:
            messagebox.showerror("Error", "Invalid amount or insufficient balance.")
    
    def change_pin(self):
        new_pin = simpledialog.askstring("Change PIN", "Enter new 4-digit PIN:")
        if new_pin and len(new_pin) == 4 and new_pin.isdigit():
            self.PIN = new_pin
            messagebox.showinfo("Success", "PIN changed successfully!")
        else:
            messagebox.showerror("Error", "PIN must be exactly 4 digits.")
    
    def clear_screen(self):
        for widget in self.master.winfo_children():
            widget.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    atm = ATM(root)
    root.geometry("300x300")
    root.mainloop()
