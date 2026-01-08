from tkinter import *

root = Tk()
root.title('Calculator')
root.geometry('400x500')


e = Entry(
    root, 
    font=('Arial', 24, 'bold'), 
    justify=CENTER,
    bg='#f4f4f4',
    fg='#333333',               
    insertbackground='#333333'
)
e.insert(0, '0')
e.grid(
    row=0, 
    column=0, 
    columnspan=4, 
    sticky='nsew', 
    padx=10, 
    pady=20, 
    ipady=15
)


def clear():
	e.delete(0, END)
	e.insert(0, '0')


def addElement(el):
	current = e.get()
	if(current == '0'):
		e.delete(0, END)
		e.insert(0, str(el))
	else:
		e.insert(END, str(el))


clear_button = Button(root, font='Arial 15', text='C', width=5, height=2, command=clear)
clear_button.grid()

number_buttons = [{"value": 7},{"value": 8},{"value": 9},
{"value": 4},{"value": 5},{"value": 6},
{"value": 1},{"value": 2},{"value": 3},
{"value": 0},{"value": ','}]


row_val = 2
col_val = 0

for btn_data in number_buttons:
    val = btn_data["value"]

    btn = Button(root, font='Arial 15', text=str(val), width=5, height=2, command=lambda x=val: addElement(x))
    btn.grid(row=row_val, column=col_val, padx=2, pady=2)
    
    col_val += 1
    if col_val > 2: 
        col_val = 0
        row_val += 1


root.mainloop()