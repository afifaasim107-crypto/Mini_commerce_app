import tkinter as tk
from tkinter import messagebox

# ---------------- DATA ----------------
products = [
    {"name": "Laptop", "price": 120000},
    {"name": "Mouse", "price": 1500},
    {"name": "Keyboard", "price": 3000},
    {"name": "Headphones", "price": 5000},
]

cart = []

# ---------------- UI ----------------
root = tk.Tk()
root.title("Mini E-Commerce")
root.geometry("450x550")
root.configure(bg="#1e1e2e")

# Title
tk.Label(
    root,
    text="🛒 Mini-E-Commerce Store",
    font=("Segoe UI", 18, "bold"),
    fg="white",
    bg="#1e1e2e"
).pack(pady=15)

# -------- Products Frame --------
product_frame = tk.Frame(root, bg="#2a2a3c")
product_frame.pack(padx=15, pady=10, fill="x")

tk.Label(
    product_frame,
    text="Products",
    font=("Segoe UI", 12, "bold"),
    fg="white",
    bg="#2a2a3c"
).pack(pady=5)

product_list = tk.Listbox(
    product_frame,
    height=5,
    font=("Segoe UI", 11),
    bg="#f4f4f4",
    bd=0
)
product_list.pack(padx=10, pady=5, fill="x")

for p in products:
    product_list.insert(tk.END, f"{p['name']}  -  Rs {p['price']}")

# Quantity
qty_frame = tk.Frame(root, bg="#1e1e2e")
qty_frame.pack(pady=10)

tk.Label(
    qty_frame,
    text="Quantity:",
    font=("Segoe UI", 11),
    fg="white",
    bg="#1e1e2e"
).pack(side="left", padx=5)

qty_entry = tk.Entry(qty_frame, width=5, font=("Segoe UI", 11))
qty_entry.pack(side="left")

# -------- Cart Frame --------
cart_frame = tk.Frame(root, bg="#2a2a3c")
cart_frame.pack(padx=15, pady=10, fill="both", expand=True)

tk.Label(
    cart_frame,
    text="Your Cart",
    font=("Segoe UI", 12, "bold"),
    fg="white",
    bg="#2a2a3c"
).pack(pady=5)

cart_list = tk.Listbox(
    cart_frame,
    height=7,
    font=("Segoe UI", 11),
    bg="#f4f4f4",
    bd=0
)
cart_list.pack(padx=10, pady=5, fill="both", expand=True)

# ---------------- FUNCTIONS ----------------
def add_to_cart():
    selected = product_list.curselection()

    if not selected:
        messagebox.showwarning("Warning", "Please select a product")
        return

    try:
        qty = int(qty_entry.get())
        if qty <= 0:
            raise ValueError
    except ValueError:
        messagebox.showwarning("Warning", "Enter a valid quantity")
        return

    product = products[selected[0]]

    for _ in range(qty):
        cart.append(product)

    cart_list.insert(
        tk.END, f"{product['name']} x {qty}  |  Rs {product['price'] * qty}"
    )

    qty_entry.delete(0, tk.END)


def clear_cart():
    if not cart:
        messagebox.showinfo("Info", "Cart is already empty")
        return

    cart.clear()
    cart_list.delete(0, tk.END)
    messagebox.showinfo("Success", "Cart cleared")


def checkout():
    if not cart:
        messagebox.showinfo("Info", "Cart is empty")
        return

    total = sum(item["price"] for item in cart)
    messagebox.showinfo("Checkout", f"Total Bill: Rs {total}")

    cart.clear()
    cart_list.delete(0, tk.END)

# -------- Buttons --------
btn_frame = tk.Frame(root, bg="#1e1e2e")
btn_frame.pack(pady=15)

tk.Button(
    btn_frame,
    text="➕ Add to Cart",
    font=("Segoe UI", 11, "bold"),
    bg="#4CAF50",
    fg="white",
    bd=0,
    padx=12,
    pady=8,
    command=add_to_cart
).pack(side="left", padx=5)

tk.Button(
    btn_frame,
    text="🗑 Clear Cart",
    font=("Segoe UI", 11),
    bg="#f44336",
    fg="white",
    bd=0,
    padx=12,
    pady=8,
    command=clear_cart
).pack(side="left", padx=5)

tk.Button(
    btn_frame,
    text="💳 Checkout",
    font=("Segoe UI", 11),
    bg="#2196F3",
    fg="white",
    bd=0,
    padx=12,
    pady=8,
    command=checkout
).pack(side="left", padx=5)

root.mainloop()
