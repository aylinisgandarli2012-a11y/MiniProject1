from tkinter import *

window = Tk()
window.geometry("315x510")
window.resizable(False , False)
window.title("Calculator")
window.iconbitmap("calculator.ico")
window.config(bg="pink")

text1 = Label(window, text="Standard", font=("Arial", 20, "bold"), fg="black", bg="pink")
text1.place(x=10, y=10)

entry = Entry(window , width = 10, font = ("Arial", 40 , "bold"))
entry.place(x=10, y=50)

btn_clear = Button(window , text = "CLEAR" , width = 20 , height = 4 , bg = "gray")
btn_clear.place(x=10, y=140)

btn_ac = Button(window , text = "AC" , width = 9 , height = 4 , bg = "gray")
btn_ac.place(x=160, y=140)

btn_deleniye = Button(window , text = "÷" , width = 9 , height = 4 , bg = "gray")
btn_deleniye.place(x=234, y=140)

btn7 = Button(window , text = "7" , width = 9 , height = 4 , bg = "light blue")
btn7.place(x=10, y=211)

btn8 = Button(window , text = "8" , width = 9 , height = 4 , bg = "light blue")
btn8.place(x=85, y=211)

btn9 = Button(window , text = "9" , width = 9 , height = 4 , bg = "light blue")
btn9.place(x=160, y=211)

btn_x = Button(window , text = "X" , width = 9 , height = 4 , bg = "gray")
btn_x.place(x=234, y=211)

btn4 = Button(window , text = "4" , width = 9 , height = 4 , bg = "light blue")
btn4.place(x=10, y=282)

btn5 = Button(window , text = "5" , width = 9 , height = 4 , bg = "light blue")
btn5.place(x=85, y=282)

btn6 = Button(window , text = "6" , width = 9 , height = 4 , bg = "light blue")
btn6.place(x=160, y=282)

btn_minus = Button(window , text = "-" , width = 9 , height = 4 , bg = "gray")
btn_minus.place(x=234, y=282)

btn1 = Button(window , text = "1" , width = 9 , height = 4 , bg = "light blue")
btn1.place(x=10, y=353)

btn2 = Button(window , text = "2" , width = 9 , height = 4 , bg = "light blue")
btn2.place(x=85, y=353)

btn3 = Button(window , text = "3" , width = 9 , height = 4 , bg = "light blue")
btn3.place(x=160, y=353)

btn_plus = Button(window , text = "+" , width = 9 , height = 4 , bg = "gray")
btn_plus.place(x=234, y=353)

btn_pm = Button(window , text = "+/-" , width = 9 , height = 4 , bg = "gray")
btn_pm.place(x=10, y=424)

btn0 = Button(window , text = "0" , width = 9 , height = 4 , bg = "light blue")
btn0.place(x=85, y=424)

btn_tocka = Button(window , text = "." , width = 9 , height = 4 , bg = "gray")
btn_tocka.place(x=160, y=424)

btn_ravno = Button(window , text = "=" , width = 9 , height = 4 , bg = "gray")
btn_ravno.place(x=234, y=424)

window.mainloop()