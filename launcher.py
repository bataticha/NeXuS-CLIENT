import tkinter as tk
import subprocess
import os

root = tk.Tk()
root.title("NEXUS CLIENT")
root.geometry("900x550")
root.configure(bg="#090910")
root.resizable(False, False)

tk.Label(
    root, text="NEXUS",
    font=("Segoe UI", 38, "bold"),
    fg="#a56aff", bg="#090910"
).pack(pady=(65, 5))

tk.Label(
    root, text="MINECRAFT CLIENT  •  1.20.1",
    font=("Segoe UI", 12),
    fg="white", bg="#090910"
).pack(pady=10)

tk.Label(
    root, text="YOUR GAME. YOUR STYLE.",
    font=("Segoe UI", 17, "bold"),
    fg="#c5a5ff", bg="#090910"
).pack(pady=35)

def launch():
    paths = [
        os.path.join(os.environ.get("PROGRAMFILES", ""),
        "Minecraft Launcher", "MinecraftLauncher.exe")
    ]
    for path in paths:
        if os.path.exists(path):
            os.startfile(path)
            return
    subprocess.Popen(["explorer.exe", "shell:AppsFolder"])

tk.Button(
    root, text="▶  PLAY MINECRAFT",
    command=launch,
    font=("Segoe UI", 15, "bold"),
    bg="#9655ed", fg="white",
    activebackground="#b78aff",
    relief="flat", padx=35, pady=15
).pack(pady=15)

tk.Label(
    root, text="NEXUS CLIENT ALPHA 0.1",
    font=("Segoe UI", 9),
    fg="#777080", bg="#090910"
).pack(side="bottom", pady=25)

root.mainloop()
