import tkinter as tk

def show_fullscreen():
    root = tk.Tk()
    root.configure(bg="green")

    # fullscreen
    root.attributes("-fullscreen", True)
    root.attributes("-topmost", True)  # selalu di atas

    # label di tengah
    label = tk.Label(root, text="Fullscreen Hijau", font=("Arial", 40), bg="green", fg="white")
    label.pack(expand=True)

    # tutup otomatis setelah 7 detik (7000 ms)
    root.after(7000, root.destroy)

    root.mainloop()

if __name__ == "__main__":
    show_fullscreen()
