from tkinter import * 


app = Tk()
app.title("Tkinter App")

width = app.winfo_screenwidth()
height = app.winfo_screenheight()



app.geometry("%dx%d" % (width, height))
app.configure(bg='#FFE3BA')

icon = PhotoImage(file='Graphics/OK_pic.png')
app.iconphoto(False, icon)

frame_a = Frame (app, width=200, height=200)
frame_a.pack(pady=20)
frame_b = Frame (app, width=200, height=200)
frame_b.pack(side=LEFT, pady=20)

label = Label(master=frame_a, text="Great Plains Co-op", font=("Poppins", 25, "bold"), bg="#FFE3BA").pack(padx=0, pady=0)

button = Button(master=frame_b, text="Click Me", bg='white', fg='black').pack(pady=0)


app.mainloop()