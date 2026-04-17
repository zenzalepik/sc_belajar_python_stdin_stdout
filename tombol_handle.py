import tkinter as tk
import subprocess
import threading

def run_popup():
    # Jalankan subprocess untuk full_screen_popup.py
    # stdout dan stdin dihubungkan agar bisa komunikasi
    process = subprocess.Popen(
        ["python", r"C:\Users\Zain\Documents\EvoParking\gate_in\gui\components\full_screen_popup.py"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )

    # Thread untuk membaca output dari subprocess
    def read_output():
        for line in process.stdout:
            print("[POPUP OUTPUT]:", line.strip())

    threading.Thread(target=read_output, daemon=True).start()

    # Contoh: kirim pesan ke stdin subprocess
    process.stdin.write("Hello from main window!\n")
    process.stdin.flush()

def main_window():
    root = tk.Tk()
    root.title("Main Window")

    tk.Button(root, text="Run Full Screen Popup", command=run_popup).pack(pady=20)

    root.mainloop()

if __name__ == "__main__":
    main_window()
