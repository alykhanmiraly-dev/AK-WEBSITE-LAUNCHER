import tkinter as tk
import webbrowser

# ---------- Functions ----------
def open_school():
    websites = [
        "https://classroom.google.com",
        "https://mail.google.com",
        "https://docs.google.com"
    ]
    for site in websites:
        webbrowser.open_new_tab(site)

def open_entertainment():
    websites = [
        "https://www.youtube.com",
        "https://www.netflix.com",
        "https://www.spotify.com"
    ]
    for site in websites:
        webbrowser.open_new_tab(site)

def open_coding():
    websites = [
        "https://github.com",
        "https://stackoverflow.com",
        "https://replit.com"
    ]
    for site in websites:
        webbrowser.open_new_tab(site)

# ---------- UI Setup ----------
app = tk.Tk()
app.title("Smart Website Launcher")
app.geometry("350x300")

title = tk.Label(app, text="🚀 Smart Launcher", font=("Arial", 18))
title.pack(pady=20)

btn1 = tk.Button(app, text="School Mode", width=25, command=open_school)
btn1.pack(pady=5)

btn2 = tk.Button(app, text="Entertainment Mode", width=25, command=open_entertainment)
btn2.pack(pady=5)

btn3 = tk.Button(app, text="Coding Mode", width=25, command=open_coding)
btn3.pack(pady=5)

btn4 = tk.Button(app, text="Exit", width=25, command=app.quit)
btn4.pack(pady=20)

# ---------- Run App ----------
app.mainloop()