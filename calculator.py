from os import error
from tkinter import *

first_num = second_num = operator = None

def get_digit(n):
    current = label_result['text']
    new = current + str(n)
    label_result.config(text = new)

def get_oper(op):
    global first_num,operator,second_num
    first_num = int(label_result['text'])
    operator = op
    label_result.config(text="")


def get_result():
    global first_num,operator,second_num
    second_num = int(label_result['text'])

    if operator == '+':
        label_result.config(text = str(first_num + second_num))
    elif operator == '-':
        label_result.config(text = str(first_num - second_num))
    elif operator == 'x':
        label_result.config(text = str(first_num * second_num))
    else:
        if operator == '/' and second_num == 0:
            label_result.config(text=str('Error'))

        else:
            label_result.config(text=str(round(first_num / second_num, 2)))


def clear():
    label_result.config(text="")


root = Tk()
root.geometry(('280x390'))
root.config(bg='black')
root.title('CALCULATOR')
root.resizable(width=0, height=0)

label_result = Label(root, text='', bg='grey', fg='white')
label_result.grid(row=0, column=0, columnspan=15, pady=(50,25), sticky=W)
label_result.config(font=('verdana', 30, 'bold'))

btn_7 = Button(root, text='7', bg='blue', fg='white',height=2, width=5, font=('verdana', 14, 'bold'), command=lambda:get_digit(7))
btn_7.grid(row=1, column=0)

btn_8 = Button(root, text='8', bg='blue', fg='white',height=2, width=5, font=('verdana', 14, 'bold'), command=lambda:get_digit(8))
btn_8.grid(row=1, column=1)

btn_9 = Button(root, text='9', bg='blue', fg='white',height=2, width=5, font=('verdana', 14, 'bold'), command=lambda:get_digit(9))
btn_9.grid(row=1, column=2)

btn_add = Button(root, text='+', bg='blue', fg='white',height=2, width=5, font=('verdana', 14, 'bold'), command=lambda:get_oper('+'))
btn_add.grid(row=1, column=3)


btn_4 = Button(root, text='4', bg='blue', fg='white',height=2, width=5, font=('verdana', 14, 'bold'), command=lambda:get_digit(4))
btn_4.grid(row=2, column=0)

btn_5 = Button(root, text='5', bg='blue', fg='white',height=2, width=5, font=('verdana', 14, 'bold'), command=lambda:get_digit(5))
btn_5.grid(row=2, column=1)

btn_6 = Button(root, text='6', bg='blue', fg='white',height=2, width=5, font=('verdana', 14, 'bold'), command=lambda:get_digit(6))
btn_6.grid(row=2, column=2)

btn_sub = Button(root, text='-', bg='blue', fg='white',height=2, width=5, font=('verdana', 14, 'bold'), command=lambda:get_oper('-'))
btn_sub.grid(row=2, column=3)


btn_1 = Button(root, text='1', bg='blue', fg='white',height=2, width=5, font=('verdana', 14, 'bold'), command=lambda:get_digit(1))
btn_1.grid(row=3, column=0)

btn_2 = Button(root, text='2', bg='blue', fg='white',height=2, width=5, font=('verdana', 14, 'bold'), command=lambda:get_digit(2))
btn_2.grid(row=3, column=1)

btn_3 = Button(root, text='3', bg='blue', fg='white',height=2, width=5, font=('verdana', 14, 'bold'), command=lambda:get_digit(3))
btn_3.grid(row=3, column=2)

btn_mul = Button(root, text='X', bg='blue', fg='white',height=2, width=5, font=('verdana', 14, 'bold'), command=lambda:get_oper('*'))
btn_mul.grid(row=3, column=3)


btn_clr = Button(root, text='C', bg='blue', fg='white',height=2, width=5, font=('verdana', 14, 'bold'), command=clear)
btn_clr.grid(row=4, column=0)

btn_0 = Button(root, text='0', bg='blue', fg='white',height=2, width=5, font=('verdana', 14, 'bold'), command=lambda:get_digit(0))
btn_0.grid(row=4, column=1)

<<<<<<< HEAD
btn_equal = Button(root, text='=', bg='blue', fg='white',height=2, width=5, font=('verdana', 14, 'bold'), command=get_result)
btn_equal.grid(row=4, column=2)
=======
btn_eql = Button(root, text='=', bg='blue', fg='white',height=2, width=5, font=('verdana', 14, 'bold'), command=get_result)
btn_eql.grid(row=4, column=2)
>>>>>>> 7f38547e874c4cc1c154d3b22b96b70ab8ed69f4

btn_div = Button(root, text='/', bg='blue', fg='white',height=2, width=5, font=('verdana', 14, 'bold'), command=lambda:get_oper('/'))
btn_div.grid(row=4, column=3)



root.mainloop()