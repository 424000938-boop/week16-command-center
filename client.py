import tkinter as tk
import requests

API_URL = "http://127.0.0.1:8000/api/status/"


def refresh():
    try:
        r = requests.get(API_URL, timeout=5)
        if r.status_code == 200:
            data = r.json()
            status_label.config(text=f"Server status: {data['status']}", fg="green")
            count_label.config(text=f"Guestbook entries: {data['entry_count']}")
            latest_label.config(text=f"Latest entry: {data['latest_entry_time']}")
        else:
            status_label.config(text=f"Error: HTTP {r.status_code}", fg="red")
    except requests.exceptions.ConnectionError:
        status_label.config(text="Server unreachable", fg="red")
        count_label.config(text="")
        latest_label.config(text="")
    except requests.exceptions.Timeout:
        status_label.config(text="Request timed out", fg="red")


root = tk.Tk()
root.title("Remote Command Center")
root.geometry("400x250")

tk.Label(root, text="Remote Command Center", font=("Arial", 16, "bold")).pack(pady=10)
status_label = tk.Label(root, text="Press Refresh", font=("Arial", 12))
status_label.pack(pady=5)
count_label = tk.Label(root, text="", font=("Arial", 12))
count_label.pack(pady=5)
latest_label = tk.Label(root, text="", font=("Arial", 12))
latest_label.pack(pady=5)
tk.Button(root, text="Refresh", command=refresh).pack(pady=15)

root.mainloop()