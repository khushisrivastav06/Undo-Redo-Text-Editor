
import tkinter as tk
from tkinter import filedialog

# Create the main application window
root = tk.Tk()

# Create two stacks
undo_stack = []
redo_stack = []

# Function to save text state
def save_state():
    current_text = text_area.get("1.0", "end-1c")
    undo_stack.append(current_text)
    redo_stack.clear()
    update_history()


# Set window title
root.title("Undo-Redo Text Editor")

# Set window dimensions
root.geometry("1000x800")

# Set background color
root.configure(bg="#E6DCFF")


# Main heading
title_label = tk.Label(
    root,
    text="My Text Editor",
    font=("Arial", 24, "bold"),
    bg="#E6DCFF",
    fg="#39245C"
)
title_label.pack(pady=20)
# Stack status panel
history_label = tk.Label(
    root,
    text="Undo Stack: 1  |  Redo Stack: 0",
    font=("Arial", 11, "bold"),
    bg="#E6DCFF",
    fg="#39245C"
)
history_label.pack(pady=5)
# Update stack information
def update_history():
    history_label.config(
        text=f"Undo Stack: {len(undo_stack)}  |  Redo Stack: {len(redo_stack)}"
    )
    undo_display.delete(0, tk.END)
    for item in undo_stack:
        undo_display.insert(tk.END, item if item else "(Empty)")

    redo_display.delete(0, tk.END)
    for item in redo_stack:
        redo_display.insert(tk.END, item if item else "(Empty)")
            # Enable or disable Undo button
    if len(undo_stack) > 1:
        undo_button.config(state="normal")
    else:
        undo_button.config(state="disabled")

    # Enable or disable Redo button
    if redo_stack:
        redo_button.config(state="normal")
    else:
        redo_button.config(state="disabled")

# Text editing area
text_area = tk.Text(
    root,
    font=("Arial", 14),
    wrap="word",
    undo=False,
    bg="white",
    fg="#333333",
    padx=15,
    pady=15,
    height=12
)
text_area.pack(
    fill="both",
    expand=False,
    padx=30,
    pady=5
)

# Detect typing actions
typing_job = None

def on_text_change(event=None):
    global typing_job

    # Ignore Undo and Redo keyboard shortcuts
    if event and event.keysym.lower() in ("z", "y"):
        if event.state & 0x4:
            return

    if typing_job is not None:
        root.after_cancel(typing_job)

    typing_job = root.after(700, save_state)
text_area.bind("<KeyRelease>", on_text_change)
# Stack Visualizer
visualizer_frame = tk.Frame(root, bg="#E6DCFF")
visualizer_frame.pack(pady=5)

# Undo Stack heading
undo_label = tk.Label(
    visualizer_frame,
    text="Undo Stack",
    font=("Arial", 11, "bold"),
    bg="#E6DCFF",
    fg="#39245C"
)
undo_label.pack(side="left", padx=20)

# Redo Stack heading
redo_label = tk.Label(
    visualizer_frame,
    text="Redo Stack",
    font=("Arial", 11, "bold"),
    bg="#E6DCFF",
    fg="#39245C"
)
redo_label.pack(side="left", padx=20)
# Undo Stack display
undo_display = tk.Listbox(
    visualizer_frame,
    height=4,
    width=30,
    font=("Arial", 10),
    bg="white",
    fg="#39245C"
)
undo_display.pack(side="left", padx=10)

# Redo Stack display
redo_display = tk.Listbox(
    visualizer_frame,
    height=4,
    width=30,
    font=("Arial", 10),
    bg="white",
    fg="#39245C"
)
redo_display.pack(side="left", padx=10)
# Keyboard shortcuts


# Undo function
def undo():
    if len(undo_stack) > 1:
        current_text = undo_stack.pop()
        redo_stack.append(current_text)

        text_area.delete("1.0", tk.END)
        text_area.insert("1.0", undo_stack[-1])
        update_history()


# Redo function
def redo():
    if redo_stack:
        current_text = redo_stack.pop()
        undo_stack.append(current_text)

        text_area.delete("1.0", tk.END)
        text_area.insert("1.0", current_text)
        update_history()
        # Save file function
def save_file():
    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt")]
    )

    if file_path:
        content = text_area.get("1.0", "end-1c")

        with open(file_path, "w") as file:
            file.write(content)
            # Open file function
def open_file():
    file_path = filedialog.askopenfilename(
        filetypes=[("Text Files", "*.txt")]
    )

    if file_path:
        with open(file_path, "r") as file:
            content = file.read()

        text_area.delete("1.0", tk.END)
        text_area.insert("1.0", content)

        undo_stack.clear()
        redo_stack.clear()
        undo_stack.append(content)
        update_history()
        # Clear all text function
def clear_text():
    current_text = text_area.get("1.0", "end-1c")

    if current_text:
        if not undo_stack or undo_stack[-1] != current_text:
            undo_stack.append(current_text)

        text_area.delete("1.0", tk.END)
        undo_stack.append("")
        redo_stack.clear()
        update_history()
        # Ctrl + Y keyboard shortcut
# Keyboard shortcuts
root.bind_all("<Control-KeyPress-z>", lambda event: (undo(), "break")[1])
root.bind_all("<Control-KeyPress-y>", lambda event: (redo(), "break")[1])
        # Button frame
button_frame = tk.Frame(root, bg="#E6DCFF")
button_frame.pack(pady=10)
# Open file function
# Save button
save_button = tk.Button(
    button_frame,
    text="Save File",
    command=save_file,
    font=("Arial", 12, "bold"),
    bg="#5B8C85",
    fg="white",
    width=12
)
save_button.pack(side="left", padx=10)

# Open button
open_button = tk.Button(
    button_frame,
    text="Open File",
    command=open_file,
    font=("Arial", 12, "bold"),
    bg="#547AA5",
    fg="white",
    width=12
)
open_button.pack(side="left", padx=10)
# Clear All button
clear_button = tk.Button(
    button_frame,
    text="Clear All",
    command=clear_text,
    font=("Arial", 12, "bold"),
    bg="#C76D75",
    fg="white",
    width=12
)
clear_button.pack(side="left", padx=10)

# Undo button
undo_button = tk.Button(
    button_frame,
    text="↶ Undo",
    command=undo,
    font=("Arial", 12, "bold"),
    bg="#8B6BC1",
    fg="white",
    width=12
)
undo_button.pack(side="left", padx=10)

# Redo button
redo_button = tk.Button(
    button_frame,
    text="↷ Redo",
    command=redo,
    font=("Arial", 12, "bold"),
    bg="#6C8EBF",
    fg="white",
    width=12
)
redo_button.pack(side="left", padx=10)
# Save initial empty state
save_state()








# Run the application
root.mainloop()
