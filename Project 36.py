import tkinter as tk
def convert():
    try:
        inches = float(entry.get())
        cm = inches * 2.54
        result.set(str(cm))
    except:
        result.set("")
root = tk.Tk()
root.title("Inches to cm")
entry = tk.Entry(root)
entry.pack(padx=10, pady=5)
button = tk.Button(root, text="Convert", command=convert)
button.pack(padx=10, pady=5)
result = tk.StringVar()
label = tk.Label(root, textvariable=result)
label.pack(padx=10, pady=5)
root.mainloop()
