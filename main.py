import tkinter as tk

window = tk.Tk()

window.title("Aplikasi Kasir")
window.geometry("1080x720")

total = 0

def tambah_barang():
    global total

    nama = input_nama.get()
    harga = int(input_harga.get())
    jumlah = int(input_jumlah.get())

    subtotal = harga * jumlah

    total += subtotal

    keranjang.insert(tk.END, f"{nama} - {jumlah} x {harga} = {subtotal}")

    label_total.config(text=f"Total: {total}")


tk.Label(
    window, 
    text="Selamat Datang di Aplikasi Kasir", 
    font=("Arial", 20, "bold")
).pack(pady=20)

# Nama Barang
label_nama = tk.Label(window, text="Nama Produk:")
label_nama.pack()  

input_nama = tk.Entry(window)
input_nama.pack()

# Harga Barang
label_harga = tk.Label(window, text="Harga Produk:")
label_harga.pack()

input_harga = tk.Entry(window)
input_harga.pack()

#Jumlah Barang
label_jumlah = tk.Label(window, text="Jumlah Produk:") 
label_jumlah.pack()

input_jumlah = tk.Entry(window) 
input_jumlah.pack()

# Tombol Tambah Barang
tk.Button(
    window, 
    text="Tambah ke Keranjang", 
    command=tambah_barang
).pack(pady=20)


keranjang = tk.Listbox(window, width=50)
keranjang.pack(pady=20)

label_total = tk.Label(
    window, 
    text="Total: 0", 
    font=("Arial", 16, "bold"))
label_total.pack(pady=10)

window.mainloop()

