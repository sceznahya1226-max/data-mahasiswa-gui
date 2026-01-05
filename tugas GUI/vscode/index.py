import tkinter as tk
from tkinter import messagebox
    
def submit_data():
    nama = entry_nama.get()
    npm = entry_npm.get()
    jk = gender.get()
    umur = entry_umur.get()
    no_hp = entry_hp.get()
    alamat = text_alamat.get("1.0", tk.END).strip()

    data = f"""
Nama          : {nama}
NPM           : {npm}
Jenis Kelamin : {jk}
Umur          : {umur}
No HP         : {no_hp}
Alamat        : {alamat}
    """

    messagebox.showinfo("Data Mahasiswa", data)

# Window utama
root = tk.Tk()
root.title("Input Data Mahasiswa")
root.geometry("400x450")

# Label & Entry
tk.Label(root, text="Nama").pack()
entry_nama = tk.Entry(root, width=40)
entry_nama.pack()

tk.Label(root, text="NPM").pack()
entry_npm = tk.Entry(root, width=40)
entry_npm.pack()

tk.Label(root, text="Jenis Kelamin").pack()
gender = tk.StringVar(value="Laki-laki")
tk.Radiobutton(root, text="Laki-laki", variable=gender, value="Laki-laki").pack()
tk.Radiobutton(root, text="Perempuan", variable=gender, value="Perempuan").pack()

tk.Label(root, text="Umur").pack()
entry_umur = tk.Entry(root, width=40)
entry_umur.pack()

tk.Label(root, text="No HP").pack()
entry_hp = tk.Entry(root, width=40)
entry_hp.pack()

tk.Label(root, text="Alamat").pack()
text_alamat = tk.Text(root, height=4, width=30)
text_alamat.pack()

# Button
tk.Button(root, text="Submit", command=submit_data).pack(pady=10)

root.mainloop()
