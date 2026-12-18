import tkinter as tk

root = tk.Tk()
root.title("LKR Currency Converter")
root.geometry("300x300")

# 1. Entry widget to input LKR amount
tk.Label(root, text="Enter Amount in LKR:", font=("arial", 12)).pack(pady=10)
lkr_entry = tk.Entry(root, font=("Arial", 12))
lkr_entry.pack(pady=5)

# 2. Dropdown menu to select currency
tk.Label(root, text="Convert to:", font=("Arial", 12)).pack(pady=5)
selected_currency = tk.StringVar()
selected_currency.set("USD")  # Default selected currency

currency_dropdown = tk.OptionMenu(root, selected_currency, "USD", "GBP", "AUD")
currency_dropdown.config(font=("Arial", 12))
currency_dropdown.pack(pady=5)

# 3. Button to convert
def convert_currency():
    try:
        amount_lkr = float(lkr_entry.get())
        currency = selected_currency.get()

    
        rates = {
            "USD": 0.0031,
            "GBP": 0.0024,
            "AUD": 0.0047
        }

        converted = amount_lkr * rates[currency]
        result_label.config(
            text=f"{amount_lkr:.2f} LKR = {converted:.2f} {currency}"
        )
    except ValueError:
        result_label.config(text="Please enter a valid number.")

convert_button = tk.Button(root, text="Convert", font=("Arial", 12), command=convert_currency)
convert_button.pack(pady=10)


result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.pack(pady=10)


root.mainloop()
