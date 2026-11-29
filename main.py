import hashlib
import tkinter as tk
root = tk.Tk()

stored_hash = "3b612c75a7b5048a435fb6ec81e52ff92d6d795a8b5a9c17070f6a63c97a53b2"

password = input("Enter Password:")

entered_hash = hashlib.sha256(password.encode()).hexdigest()

def admin2():
    global total
    total += 100000

if entered_hash == stored_hash:
    print("Login Successful")
    admin_button = tk.Button(root, text=+100000, command=admin2)
    admin_button.pack()
else:
    print("Guest User")


root.geometry("700x500")

total = 0
click_power = 1
up_cost = 25
NEM = "Not Enough Money"
auto_click_power = 1
auto_up = 10

def btn_clicked():
    global total,click_power,up_cost
    total+=click_power

    btn.config(text=f"Total: {total}")

def upbtn_clicked():
    global total,click_power,up_cost
    if total < up_cost:
        NEMlabel.config(fg="Black")
    else:
        total-=up_cost
        up_cost += 25
        click_power += 1
        NEMlabel.config(fg="White")
    upgbtn.config(text=f"Cost: {up_cost}")
    btn.config(text=f"Total: {total}")

def auto_click():
    global total,click_power,up_cost
    total+=auto_click_power
    btn.config(text=f"Total: {total}")
    root.after(1000, auto_click)
    auto_clicker.config(state="disabled")

def auto():
    auto_click()

def autoupg():
    global total,auto_click_power,auto_up
    if total < auto_up:
        NEMlabel.config(fg="Black")
    else:
        total-=auto_up
        auto_up += 10
        auto_click_power += 1
        NEMlabel.config(fg="White")
    upgauto.config(text=f"Cost: {auto_up}")

NEMlabel = tk.Label(root, text=NEM, bg="white", fg="White")
auto_clicker = tk.Button(root, text="Auto", command=auto)
btn = tk.Button(root, text="Total: 0", command=btn_clicked, pady=10, padx=20)
upgbtn = tk.Button(root, text="Upgrade", command=upbtn_clicked)
upgauto = tk.Button(root, text="Upgrade Auto", command=autoupg)

upgbtn.pack()
btn.pack()
NEMlabel.pack()
auto_clicker.pack()
upgauto.pack()

root.config(bg="white")
root.mainloop()
