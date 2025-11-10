from tkinter import Tk, Entry, Button, StringVar

class Calculator:
    def __init__(self, master):
        master.title("Calculator")
        master.geometry("357x420+0+0")
        master.config(bg="#9EC6F3")
        master.resizable(False, False)
        
      
        self.entry_value = ''
        self.equation = StringVar()

        Entry(master, width=17, bg='#9FB3DF', font=('Arial Bold', 28),textvariable=self.equation, justify='right').place(x=0, y=0)
        
        Button(master, width=11, height=4, text='(', relief='flat', bg='#F7CFD8', command=lambda: self.show('(')).place(x=0, y=50)
        Button(master, width=11, height=4, text=')', relief='flat', bg='#F7CFD8', command=lambda: self.show(')')).place(x=90, y=50)
        Button(master, width=11, height=4, text='%', relief='flat', bg='#F7CFD8', command=lambda: self.show('%')).place(x=180, y=50)
        Button(master, width=11, height=4, text='/', relief='flat', bg='#F7CFD8', command=lambda: self.show('/')).place(x=270, y=50)
        Button(master, width=11, height=4, text='7', relief='flat', bg='#F4F8D3', command=lambda: self.show(7)).place(x=0, y=125)
        Button(master, width=11, height=4, text='8', relief='flat', bg='#F4F8D3', command=lambda: self.show(8)).place(x=90, y=125)
        Button(master, width=11, height=4, text='9', relief='flat', bg='#F4F8D3', command=lambda: self.show(9)).place(x=180, y=125)
        Button(master, width=11, height=4, text='X', relief='flat', bg='#B7B1F2', command=lambda: self.show('*')).place(x=270, y=125)
        Button(master, width=11, height=4, text='4', relief='flat', bg='#F4F8D3', command=lambda: self.show(4)).place(x=0, y=200)
        Button(master, width=11, height=4, text='5', relief='flat', bg='#F4F8D3', command=lambda: self.show(5)).place(x=90, y=200)
        Button(master, width=11, height=4, text='6', relief='flat', bg='#F4F8D3', command=lambda: self.show(6)).place(x=180, y=200)
        Button(master, width=11, height=4, text='-', relief='flat', bg='#B7B1F2', command=lambda: self.show('-')).place(x=270, y=200)
        Button(master, width=11, height=4, text='1', relief='flat', bg='#F4F8D3', command=lambda: self.show(1)).place(x=0, y=275)
        Button(master, width=11, height=4, text='2', relief='flat', bg='#F4F8D3', command=lambda: self.show(2)).place(x=90, y=275)
        Button(master, width=11, height=4, text='3', relief='flat', bg='#F4F8D3', command=lambda: self.show(3)).place(x=180, y=275)
        Button(master, width=11, height=4, text='+', relief='flat', bg='#B7B1F2', command=lambda: self.show('+')).place(x=270, y=275)
        Button(master, width=11, height=4, text='C', relief='flat', bg='#A1EEBD', command=self.clear).place(x=0, y=350)
        Button(master, width=11, height=4, text='0', relief='flat', bg='#A1EEBD', command=lambda: self.show(0)).place(x=90, y=350)
        Button(master, width=11, height=4, text='.', relief='flat', bg='#A1EEBD', command=lambda: self.show('.')).place(x=180, y=350)
        Button(master, width=11, height=4, text='=', relief='flat', bg='#C3B1E1', command=self.solve).place(x=270, y=350)

 
    def show(self, value):
        self.entry_value += str(value)
        self.equation.set(self.entry_value)
        
    
    def clear(self):
        self.entry_value = ''
        self.equation.set(self.entry_value)
        
    
    def solve(self):
        try:
            result = eval(self.entry_value)
            self.equation.set(result)
            self.entry_value = str(result)
        except:
            self.equation.set("Error")
            self.entry_value = ''

# jalankan program
root = Tk()
Calculator(root)
root.mainloop()
