import tkinter as tk
from tkinter import ttk, messagebox
from deep_translator import  MyMemoryTranslator

def translate_text():
    text = input_text.get("1.0", tk.END).strip()

    source = source_lang.get()
    target = target_lang.get()

    if text == "":
        messagebox.showwarning("Warning", "Please enter some text!")
        return

    try:
        translated = MyMemoryTranslator(
            source=languages[source],
            target=languages[target]
        ).translate(text)

        output_text.config(state=tk.NORMAL)
        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, translated)
        output_text.config(state=tk.DISABLED)

    except Exception as e:
        print("ACTUAL ERROR:", repr(e))
        messagebox.showerror("Translation Error", str(e))



# Main window
root = tk.Tk()
root.title("AI Language Translation Tool")
root.geometry("600x550")
root.configure(bg="#EAF2F8")

# Heading
title = tk.Label(
    root,
    text="AI LANGUAGE TRANSLATOR",
    font=("Arial", 20, "bold"),
    bg="#EAF2F8"
)
title.pack(pady=15)

# Source language
tk.Label(
    root,
    text="Select Source Language",
    font=("Arial", 11, "bold"),
    bg="#EAF2F8"
).pack()


languages = {
    "English": "en-US",
    "Tamil": "ta-IN",
    "Hindi": "hi-IN",
    "French": "fr-FR",
    "Spanish": "es-ES",
    "German": "de-DE",
    "Japanese": "ja-JP",
    "Telugu": "te-IN",
    "Malayalam": "ml-IN"
}

source_lang = ttk.Combobox(
    root,
    values=list(languages.keys()),
    state="readonly"
)
source_lang.set("English")
source_lang.pack(pady=5)

# Target language
tk.Label(
    root,
    text="Select Target Language",
    font=("Arial", 11, "bold"),
    bg="#EAF2F8"
).pack()

target_lang = ttk.Combobox(
    root,
    values=list(languages.keys()),
    state="readonly"
)
target_lang.set("Tamil")
target_lang.pack(pady=5)

# Input text
tk.Label(
    root,
    text="Enter Text",
    font=("Arial", 11, "bold"),
    bg="#EAF2F8"
).pack(pady=5)

input_text = tk.Text(root, height=5, width=55)
input_text.pack(pady=5)

# Translate button
translate_button = tk.Button(
    root,
    text="TRANSLATE",
    command=translate_text,
    bg="#2874A6",
    fg="white",
    font=("Arial", 12, "bold")
)
translate_button.pack(pady=15)

# Output
tk.Label(
    root,
    text="Translated Text",
    font=("Arial", 11, "bold"),
    bg="#EAF2F8"
).pack()

output_text = tk.Text(root, height=5, width=55)
output_text.pack(pady=5)
output_text.config(state=tk.DISABLED)

root.mainloop()
