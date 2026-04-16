from tkinter import*
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox




class Help:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")

        title_lbl=Label(self.root,text="HELP DESK",font=("times new roman",35,"bold"),bg="white",fg="blue")
        title_lbl.place(x=0,y=0,width=1530,height=45)

        img_top=Image.open(r'img/help.webp')
        img_top = img_top.resize((1530,720), Image.Resampling.LANCZOS)
        self.photoimg_top=ImageTk.PhotoImage(img_top)

        f_lbl=Label(self.root,image=self.photoimg_top)
        f_lbl.place(x=0,y=55,width=1530,height=720)
        
        dev_Label=Label(f_lbl,text="Email:adityahofficial@gmail.com",font=("times new roman",20,"bold"),bg="white",fg="black")
        dev_Label.place(x=630,y=260)




if __name__ == "__main__":      
    root = Tk()
    obj = Help(root)
    root.mainloop()