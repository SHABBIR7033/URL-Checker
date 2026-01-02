import re
import tkinter as tk
from tkinter import ttk

# ---- Function that analyzes URL and returns list of suggestions ----
def url_analyzer(url):
    suggestion = []

    if not url:
        suggestion.append("Empty input.")
        return suggestion

    if len(url) > 80:
        suggestion.append("URL length is unusually long.")
    if '@' in url:
        suggestion.append("Contains '@' character — possible redirect trick.")
    if not url.lower().startswith("https://"):
        suggestion.append("Missing 'https' — insecure connection.")
    if re.match(r"https?:\/\/\d+\.\d+\.\d+\.\d+", url):
        suggestion.append("Uses an IP address instead of a domain name.")

    return suggestion


# ---- Button action ----
def check_url():
    url = entry.get().strip()
    suggestion = url_analyzer(url)

    if len(suggestion) == 0:
        result_label.config(text="✅ SAFE URL", fg="#00FF7F")
        reasons_text.config(state="normal")
        reasons_text.delete("1.0", tk.END)
        reasons_text.insert(tk.END, "No issues found. The URL seems safe.")
        reasons_text.config(state="disabled", fg="#00FF7F")
    else:
        result_label.config(text="⚠️ SUSPICIOUS URL", fg="#FF4444")
        reasons_text.config(state="normal")
        reasons_text.delete("1.0", tk.END)
        for s in suggestion:
            reasons_text.insert(tk.END, "• " + s + "\n")
        reasons_text.config(state="disabled", fg="#FFB86C")


def clear_all():
    entry.delete(0, tk.END)
    result_label.config(text="")
    reasons_text.config(state="normal")
    reasons_text.delete("1.0", tk.END)
    reasons_text.config(state="disabled")


# ---- Build GUI ----
root = tk.Tk()
root.title("Phishing URL Detector")
root.geometry("480x280")
root.resizable(False, False)
root.config(bg="#1e1e2f")

# Title
title = tk.Label(root, text="🔍 URL PHISHING DETECTOR",
                 font=("Segoe UI", 16, "bold"), fg="#ff79c6", bg="#1e1e2f")
title.pack(pady=10)

# Input
entry_label = tk.Label(root, text="Enter URL:", fg="#8be9fd",
                       bg="#1e1e2f", font=("Segoe UI", 10))
entry_label.pack()

entry = tk.Entry(root, width=50, font=("Segoe UI", 11))
entry.pack(pady=6)

# Buttons
button_frame = ttk.Frame(root)
button_frame.pack(pady=6)

check_btn = tk.Button(button_frame, text="Check URL", command=check_url,
                      bg="#50fafa", fg="#000", font=("Segoe UI", 10, "bold"),
                      relief="flat", padx=8, pady=4)
check_btn.pack(side="left", padx=6)

clear_btn = tk.Button(button_frame, text="Clear", command=clear_all,
                      bg="#ffb86c", fg="#000", relief="flat",
                      font=("Segoe UI", 10, "bold"), padx=8, pady=4)
clear_btn.pack(side="left", padx=6)

# Result label
result_label = tk.Label(root, text="", font=("Segoe UI", 13, "bold"), bg="#1e1e2f")
result_label.pack(pady=6)

# Compact Suggestions box
reasons_text = tk.Text(root, height=4, width=50, wrap="word",
                       state="disabled", font=("Segoe UI", 10),
                       bg="#282a36", fg="#f8f8f2", relief="flat", padx=8, pady=6)
reasons_text.pack(pady=4)

root.bind("<Return>", lambda event: check_url())
root.mainloop()