import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date
import math

# Graphic ke liye - agar matplotlib nahi hai to: pip install matplotlib
try:
    import matplotlib.pyplot as plt
    HAS_PLOT = True
except:
    HAS_PLOT = False

root = tk.Tk()
root.title("Calculator Suite - All in One")
root.geometry("560x640")
root.configure(bg="#0A1128")

tk.Label(root, text="Calculator Suite", font=("Arial", 22, "bold"), bg="#0A1128", fg="white").pack(pady=8)
tk.Label(root, text="PYTHON / TKINTER - Advance + Scientific + Graphic", font=("Arial", 10), bg="#0A1128", fg="#7DD3FC").pack()

notebook = ttk.Notebook(root)
notebook.pack(pady=10, padx=12, fill="both", expand=True)

# ============ 1. SCIENTIFIC + DECIMAL CALCULATOR ============
f1 = tk.Frame(notebook, bg="#1E293B")
notebook.add(f1, text=" Calculator ")

entry = tk.Entry(f1, font=("Arial", 22), justify="right", bg="#0F172A", fg="#7DD3FC", borderwidth=0)
entry.pack(fill="x", padx=10, pady=12, ipady=12)

def click(v):
    entry.insert(tk.END, str(v))
def clear_all():
    entry.delete(0, tk.END)
def back():
    entry.delete(len(entry.get())-1, tk.END)
def calc():
    try:
        exp = entry.get().replace("×","*").replace("÷","/").replace("^","**").replace("√","math.sqrt")
        # Decimal ke liye eval me float handle ho jayega
        result = eval(exp, {"math": math, "__builtins__": {}})
        entry.delete(0, tk.END)
        entry.insert(0, str(round(float(result), 10)).rstrip('0').rstrip('.') if '.' in str(result) else str(result))
    except Exception as e:
        messagebox.showerror("Error", f"Galat Calculation!\n{e}")

def sci(func):
    try:
        v = float(entry.get())
        res = 0
        if func == "sqrt": res = math.sqrt(v)
        elif func == "square": res = v**2
        elif func == "cube": res = v**3
        elif func == "1/x": res = 1/v
        elif func == "sin": res = math.sin(math.radians(v))
        elif func == "cos": res = math.cos(math.radians(v))
        elif func == "tan": res = math.tan(math.radians(v))
        elif func == "log": res = math.log10(v)
        elif func == "ln": res = math.log(v)
        elif func == "pi": res = math.pi
        elif func == "e": res = math.e
        elif func == "%": res = v/100
        elif func == "!":
            res = math.factorial(int(v))
        entry.delete(0, tk.END)
        entry.insert(0, str(round(float(res), 10)))
    except:
        messagebox.showerror("Error", "Pehle number daalo!")

# Scientific Row
sci_frame = tk.Frame(f1, bg="#1E293B")
sci_frame.pack(pady=2)
sci_btns = ["√","x²","x³","1/x","sin","cos","tan","log","ln","π","%","!"]
for i, b in enumerate(sci_btns):
    mp = {"√":"sqrt","x²":"square","x³":"cube","1/x":"1/x","sin":"sin","cos":"cos","tan":"tan","log":"log","ln":"ln","π":"pi","%":"%","!":"!"}
    # pi ke liye alag
    if b == "π":
        cmd = lambda: click(math.pi)
    else:
        cmd = lambda x=mp[b]: sci(x)
    tk.Button(sci_frame, text=b, width=5, height=1, bg="#0EA5E9", fg="white", font=("Arial", 10, "bold"), command=cmd).grid(row=i//6, column=i%6, padx=2, pady=2)

btn_frame = tk.Frame(f1, bg="#1E293B")
btn_frame.pack(pady=5)
buttons = ["C","⌫","(",")","÷","7","8","9","×","4","5","6","-","1","2","3","+","0",".","00","="]
r,c = 0,0
for b in buttons:
    if b=="C": cmd=clear_all
    elif b=="⌫": cmd=back
    elif b=="=": cmd=calc
    elif b=="÷": cmd=lambda: click("÷")
    elif b=="×": cmd=lambda: click("×")
    else: cmd=lambda x=b: click(x)
    color = "#3B82F6" if b=="=" else "#EF4444" if b=="C" else "#334155"
    tk.Button(btn_frame, text=b, width=6, height=2, bg=color, fg="white", font=("Arial", 12, "bold"), command=cmd).grid(row=r, column=c, padx=2, pady=2)
    c+=1
    if c==5:
        c=0; r+=1

# ============ 2. BMI ============
f2 = tk.Frame(notebook, bg="#1E293B")
notebook.add(f2, text=" BMI ")
tk.Label(f2, text="Weight (kg):", bg="#1E293B", fg="white", font=("Arial", 12)).pack(pady=(20,5))
w_e = tk.Entry(f2, font=("Arial", 14)); w_e.pack()
tk.Label(f2, text="Height (cm):", bg="#1E293B", fg="white", font=("Arial", 12)).pack(pady=(15,5))
h_e = tk.Entry(f2, font=("Arial", 14)); h_e.pack()
bmi_lbl = tk.Label(f2, text="", bg="#1E293B", fg="#7DD3FC", font=("Arial", 14, "bold")); bmi_lbl.pack(pady=15)
def calc_bmi():
    try:
        w=float(w_e.get()); h=float(h_e.get())/100
        bmi=w/(h*h)
        cat="Underweight" if bmi<18.5 else "Normal" if bmi<25 else "Overweight" if bmi<30 else "Obese"
        bmi_lbl.config(text=f"BMI: {bmi:.2f}\nCategory: {cat}")
    except: messagebox.showerror("Error","Sahi Weight / Height daalo!")
tk.Button(f2, text="Calculate BMI", bg="#3B82F6", fg="white", font=("Arial", 12, "bold"), command=calc_bmi).pack()

# ============ 3. CURRENCY ============
f3 = tk.Frame(notebook, bg="#1E293B")
notebook.add(f3, text=" Currency ")
tk.Label(f3, text="Amount:", bg="#1E293B", fg="white", font=("Arial", 12)).pack(pady=(20,5))
cur_e = tk.Entry(f3, font=("Arial", 14)); cur_e.pack()
tk.Label(f3, text="From:", bg="#1E293B", fg="white").pack(pady=(10,2))
from_cb = ttk.Combobox(f3, values=["USD","INR","EUR","GBP","JPY"], state="readonly"); from_cb.set("USD"); from_cb.pack()
tk.Label(f3, text="To:", bg="#1E293B", fg="white").pack(pady=(10,2))
to_cb = ttk.Combobox(f3, values=["USD","INR","EUR","GBP","JPY"], state="readonly"); to_cb.set("INR"); to_cb.pack()
cur_lbl = tk.Label(f3, text="", bg="#1E293B", fg="#7DD3FC", font=("Arial", 14, "bold")); cur_lbl.pack(pady=15)
# Rates in USD base (approx)
rates = {"USD":1,"INR":83.0,"EUR":0.92,"GBP":0.79,"JPY":149.0}
def convert_cur():
    try:
        v=float(cur_e.get()); f=from_cb.get(); t=to_cb.get()
        usd=v/rates[f]; res=usd*rates[t]
        cur_lbl.config(text=f"{v} {f} = {res:.2f} {t}")
    except: messagebox.showerror("Error","Amount daalo!")
tk.Button(f3, text="Convert Currency", bg="#3B82F6", fg="white", font=("Arial", 12, "bold"), command=convert_cur).pack(pady=10)

# ============ 4. WEIGHT + CM / LENGTH ============
f4 = tk.Frame(notebook, bg="#1E293B")
notebook.add(f4, text=" Weight / CM ")
tk.Label(f4, text="Value daalo:", bg="#1E293B", fg="white", font=("Arial", 12)).pack(pady=(20,5))
conv_e = tk.Entry(f4, font=("Arial", 14)); conv_e.pack()
conv_lbl = tk.Label(f4, text="", bg="#1E293B", fg="#7DD3FC", font=("Arial", 11, "bold"), justify="left"); conv_lbl.pack(pady=15)
def convert_all():
    try:
        v=float(conv_e.get())
        conv_lbl.config(text=f"--- WEIGHT ---\n{v} Kg = {v*1000:.0f} Gram = {v*2.20462:.2f} Pound = {v*35.274:.2f} Ounce\n\n--- LENGTH / CM ---\n{v} CM = {v/100:.4f} Meter = {v/1000:.4f} Km = {v/2.54:.2f} Inch\n= {v/30.48:.2f} Feet = {v/100000:.6f} Mile\n\n--- DECIMAL ---\n{v} = {v:.2f} (2 decimal) | {v:.4f} (4 decimal)")
    except: messagebox.showerror("Error","Number daalo!")
tk.Button(f4, text="Convert Weight + CM", bg="#3B82F6", fg="white", font=("Arial", 12, "bold"), command=convert_all).pack()

# ============ 5. GRAPHIC CALCULATOR ============
f5 = tk.Frame(notebook, bg="#1E293B")
notebook.add(f5, text=" Graphic ")
tk.Label(f5, text="Graphic Calculator", bg="#1E293B", fg="white", font=("Arial", 14, "bold")).pack(pady=15)
tk.Label(f5, text="Example: x**2 , x**3 , 2*x+5 , sin(x)", bg="#1E293B", fg="gray", font=("Arial", 10)).pack()
graph_e = tk.Entry(f5, font=("Arial", 14), width=30); graph_e.insert(0, "x**2"); graph_e.pack(pady=10)
def draw_graph():
    if not HAS_PLOT:
        messagebox.showerror("Error","matplotlib install karo:\npip install matplotlib")
        return
    try:
        import numpy as np
        x = np.linspace(-10, 10, 400)
        # y = user ka formula
        y = eval(graph_e.get(), {"x": x, "np": np, "sin": np.sin, "cos": np.cos, "tan": np.tan, "sqrt": np.sqrt})
        plt.figure(figsize=(6,4))
        plt.plot(x, y, color="#3B82F6", linewidth=2)
        plt.grid(True); plt.axhline(0, color="black"); plt.axvline(0, color="black")
        plt.title(f"y = {graph_e.get()}")
        plt.xlabel("x"); plt.ylabel("y")
        plt.show()
    except Exception as e:
        messagebox.showerror("Error", f"Graph nahi bana!\n{e}")
tk.Button(f5, text="Draw Graph", bg="#3B82F6", fg="white", font=("Arial", 12, "bold"), command=draw_graph).pack(pady=10)
tk.Label(f5, text="Tips: x**2 = Parabola\nx**3 = Cubic\n2*x+5 = Line", bg="#1E293B", fg="#7DD3FC", font=("Arial", 10)).pack(pady=10)

# ============ 6. AGE ============
f6 = tk.Frame(notebook, bg="#1E293B")
notebook.add(f6, text=" Age ")
tk.Label(f6, text="Birth Year:", bg="#1E293B", fg="white").pack(pady=(20,5)); y_e=tk.Entry(f6, font=("Arial", 14)); y_e.pack()
tk.Label(f6, text="Month (1-12):", bg="#1E293B", fg="white").pack(pady=(10,5)); m_e=tk.Entry(f6, font=("Arial", 14)); m_e.pack()
tk.Label(f6, text="Date (1-31):", bg="#1E293B", fg="white").pack(pady=(10,5)); d_e=tk.Entry(f6, font=("Arial", 14)); d_e.pack()
age_lbl=tk.Label(f6, text="", bg="#1E293B", fg="#7DD3FC", font=("Arial", 13, "bold")); age_lbl.pack(pady=15)
def calc_age():
    try:
        dob=date(int(y_e.get()), int(m_e.get()), int(d_e.get())); today=date.today()
        age=today.year-dob.year-((today.month,today.day)<(dob.month,dob.day))
        age_lbl.config(text=f"Age: {age} Years\nTotal Days: {(today-dob).days}")
    except: messagebox.showerror("Error","Sahi Date daalo!")
tk.Button(f6, text="Calculate Age", bg="#3B82F6", fg="white", font=("Arial", 12, "bold"), command=calc_age).pack()

root.mainloop()