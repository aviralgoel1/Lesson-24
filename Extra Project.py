import tkinter as tk

home = tk.Tk()
home.title("Home Page")
home.geometry("1080x1920")
label = tk.Label(home, text="Hello, Tkinter!")
label.pack(pady=20)
button = tk.Button(home, text="Click Me", command=lambda: label.config(text="Button Clicked!"))
button.pack(pady=10)
home.mainloop() 

