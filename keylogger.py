import tkinter as tk

LOG_FILE = "input_log.txt"

def on_key(event):
    # Handle printable characters
    if event.char and event.char.isprintable():
        text = event.char
    else:
        # Handle special keys
        special_keys = {
            "Return": "\n",
            "space": " ",
            "Tab": "\t",
            "BackSpace": "[BACKSPACE]",
            "Escape": "[ESC]",
            "Delete": "[DELETE]",
        }
        text = special_keys.get(event.keysym, f"[{event.keysym}]")

    with open(LOG_FILE, "a", encoding="utf-8") as file:
        file.write(text)

root = tk.Tk()
root.title("Keyboard Input Logger (Application Only)")
root.geometry("500x200")

label = tk.Label(
    root,
    text="Click inside this window and type.\n"
         "Your keystrokes in THIS WINDOW ONLY\n"
         "will be saved to input_log.txt.",
    font=("Arial", 12),
    justify="center"
)
label.pack(expand=True)

root.bind("<Key>", on_key)

root.mainloop()
