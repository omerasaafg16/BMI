from tkinter import *

window = Tk()
window.title("Body Calculator")
window.minsize(width=250, height=250)


kg_label = Label(text="Enter your weight(kg):", font=("Arial", 10,))
kg_label.place(x=60, y=40)


kg_entry = Entry(width=15, font=("Arial", 10))
kg_entry.place(x=70, y=60)


cm_label = Label(text="Enter your height(cm):", font=("Arial", 10,))
cm_label.place(x=60, y=80)


cm_entry = Entry(width=15, font=("Arial", 10))
cm_entry.place(x=70, y=100)

result_label = Label(text="", font=("Arial", 10),wraplength=200, justify="center")   # başta boş
result_label.place(relx=0.5, y=180, anchor=CENTER)

def button_clicked():
    try:
        human_weight = int(kg_entry.get())
        human_height = int(cm_entry.get())
        total = human_weight / (human_height / 100) ** 2
        if total >= 40.0:
            result_label.config(text=f"Your BMI is {total:.2f}. You are an animal.")
        elif total >= 30.0:
            result_label.config(text=f"Your BMI is {total:.2f}. You are OBESE!")
        elif total >= 25.0:
            result_label.config(text=f"Your BMI is {total:.2f}. You are overweight.")
        elif total >= 18.5:
            result_label.config(text=f"Your BMI is {total:.2f}. You are normal.")
        else:
            result_label.config(text=f"Your BMI is {total:.2f}. You are made of nothing but bone.")
    except ValueError:
        result_label.config(text="Please enter a number", font=("Arial", 10))


calculator_button = Button(text="Calculate",command=button_clicked)
calculator_button.place(x=90, y=135)

window.mainloop()