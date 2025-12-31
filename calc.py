import tkinter as tk
class Calculator:
    def __init__(self,root):
        self.root=root
        self.root.title("Calculator")
        self.root.geometry("300x300")
        self.expression=""
        self.input_text=tk.StringVar()
        self.create_display()
        self.create_buttons()

    def create_display(self):
        frame=tk.Frame(self.root)
        frame.pack()
        entry=tk.Entry(frame,textvariable=self.input_text,font=("Arial",18),justify="right")
        entry.pack()

    def create_buttons(self):
        frame=tk.Frame(self.root)
        frame.pack()
        buttons=[('7',0,0),('8',0,1),('9',0,2),('+',0,3),
                 ('4',1,0),('5',1,1),('6',1,2),('-',1,3),
                 ('1',2,0),('2',2,1),('3',2,2),('*',2,3),
                 ('.',3,0),('0',3,1),('=',3,2),('/',3,3)]
        for text,row,col in buttons:
            if text=='=':
                btn=tk.Button(frame,text=text,command=self.calculate)
            else:
                btn=tk.Button(frame,text=text,command=lambda t=text:self.press(t))
            btn.grid(row=row,column=col)
        tk.Button(frame,text="clear",width=27,height=2,command=self.clear).grid(row=4,column=0,columnspan=4)
    def press(self,value):
            self.expression+=value
            self.input_text.set(self.expression)
    def calculate(self):
        try:
            result=str(eval(self.expression))
            self.expression=result
            self.input_text.set(result)
        except:
            self.input_text.set("Error")
            self.expression=""
    def clear(self):
        self.input_text.set("")
        self.expression=""

root=tk.Tk()
Calculator(root)
root.mainloop()