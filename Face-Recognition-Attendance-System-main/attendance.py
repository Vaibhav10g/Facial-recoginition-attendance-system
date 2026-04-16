from tkinter import*
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import sqlite3
import os
import csv
import cv2
from tkinter import filedialog



mydata=[]
class Attendance:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")

        #========= variables==========
        self.var_atten_id=StringVar() 
        self.var_atten_roll=StringVar()
        self.var_atten_name=StringVar()
        self.var_atten_dep=StringVar()
        self.var_atten_time=StringVar()
        self.var_atten_date=StringVar()
        self.var_atten_attendance=StringVar()

        # First Image
        img=Image.open(r"img/indian-college-students-sitting-on-stairs-studying-working-together.webp")
        img = img.resize((800,200), Image.Resampling.LANCZOS)
        self.photoimg=ImageTk.PhotoImage(img)
        f_lbl=Label(self.root,image=self.photoimg)
        f_lbl.place(x=0,y=0,width=800,height=200)

        # Second Image
        img1=Image.open(r'img/students-learning-school-their-classroom_23-2149511027.webp')
        img1 = img1.resize((800,200), Image.Resampling.LANCZOS)
        self.photoimg1=ImageTk.PhotoImage(img1)
        f_lbl=Label(self.root,image=self.photoimg1)
        f_lbl.place(x=800,y=0,width=800,height=200)

         # Background Image
        img3=Image.open(r'img/bgimage.webp')
        img3 = img3.resize((1530,710), Image.Resampling.LANCZOS)
        self.photoimg3=ImageTk.PhotoImage(img3)
        bg_img=Label(self.root,image=self.photoimg3)
        bg_img.place(x=0,y=200,width=1530,height=710)


        title_lbl=Label(bg_img,text="ATTENDANCE MANAGEMENT SYSTEM",font=("times new roman",35,"bold"),bg="WHITE",fg="GREEN")
        title_lbl.place(x=0,y=0,width=1530,height=45)

        main_frame=Frame(bg_img,bd=2)
        main_frame.place(x=20,y=50,width=1480,height=600)

        #left label frame
        Left_frame=LabelFrame(main_frame,bd=2,bg="white",fg="black", relief=RIDGE,text="Student Attendance Details",font=("times new roman",12,"bold"))
        Left_frame.place(x=10,y=10,width=730,height=580)

        img_left=Image.open(r'img/students-learning-school-their-classroom_23-2149511027.webp')
        img_left = img_left.resize((720,130), Image.Resampling.LANCZOS)
        self.photoimg_left=ImageTk.PhotoImage(img_left)

        f_lbl=Label(Left_frame,image=self.photoimg_left)
        f_lbl.place(x=5,y=0,width=720,height=130)

        left_inside_frame = Frame(Left_frame,bd=2,relief=RIDGE,bg="white")
        left_inside_frame.place(x=0,y=135,width=720,height=370)

        

        #labels and entry

        #Attendance ID
        attendanceId=Label(left_inside_frame,text="Attendance ID",font=("times new roman",12,"bold"),bg="white",fg="black")
        attendanceId.grid(row=0,column=0,padx=10,pady=5,sticky=W)

        attendanceID_entry=ttk.Entry(left_inside_frame,textvariable = self.var_atten_id,width=20,font=("times new roman",12,"bold"))
        attendanceID_entry.grid(row=0,column=1,padx=10,sticky=W)

        # Roll
        rollLabel=Label(left_inside_frame,text="Roll No",font=("times new roman",12,"bold"),bg="white",fg="black")
        rollLabel.grid(row=0,column=2,padx=4,pady=8)

        atten_roll=ttk.Entry(left_inside_frame,textvariable = self.var_atten_roll,width=20,font=("times new roman",12,"bold"))
        atten_roll.grid(row=0,column=3,padx=10,pady=8)

        #Name
        nameLabel=Label(left_inside_frame,text="Name",font=("times new roman",12,"bold"),bg="white",fg="black")
        nameLabel.grid(row=1,column=0,padx=10,pady=8,sticky=W)

        atten_name=ttk.Entry(left_inside_frame,textvariable = self.var_atten_name,width=20,font=("times new roman",12,"bold"))
        atten_name.grid(row=1,column=1,padx=10,pady=8,sticky=W)

        #Department
        depLabel=Label(left_inside_frame,text="Department",font=("times new roman",12,"bold"),bg="white",fg="black")
        depLabel.grid(row=1,column=2,padx=10,pady=8)    

        atten_dep=ttk.Entry(left_inside_frame,textvariable = self.var_atten_dep,width=20,font=("times new roman",12,"bold"))
        atten_dep.grid(row=1,column=3,padx=10,pady=8)

        #. time
        timeLabel=Label(left_inside_frame,text="Time",font=("times new roman",12,"bold"),bg="white",fg="black")
        timeLabel.grid(row=2,column=0,padx=10,pady=8,sticky=W)
        atten_time=ttk.Entry(left_inside_frame,textvariable = self.var_atten_time,width=20,font=("times new roman",12,"bold"))
        atten_time.grid(row=2,column=1,padx=10,pady=8,sticky=W)

            #date   
        dateLabel=Label(left_inside_frame,text="Date",font=("times new roman",12,"bold"),bg="white",fg="black")
        dateLabel.grid(row=2,column=2,padx=10,pady=8)    
        atten_date=ttk.Entry(left_inside_frame,textvariable = self.var_atten_date,width=20,font=("times new roman",12,"bold"))
        atten_date.grid(row=2,column=3,padx=10,pady=8)

         #Attendance Status
        statusLabel=Label(left_inside_frame,text="Attendance Status",font=("times new roman", 12,"bold"),bg="white",fg="black")
        statusLabel.grid(row=3,column=0,padx=10,pady=8,sticky=W)    

        self.atten_status=ttk.Combobox(left_inside_frame,textvariable = self.var_atten_attendance,font=("times new roman",12,"bold"),width=18,state="readonly")
        self.atten_status["values"]=("Status","Present","Absent")
        self.atten_status.current(0)
        self.atten_status.grid(row=3,column=1,padx=10,pady=8,sticky=W)

        #buttons frame  
        btn_frame = Frame(left_inside_frame,bd=2,relief=RIDGE,bg="white")
        btn_frame.place(x=0,y=300,width=715,height=35)
       
        import_csv_btn=Button(btn_frame,text="Import CSV",command = self.importCsv,width=23,font=("times new roman",12,"bold"),bg="blue",fg="black")
        import_csv_btn.grid(row=0,column=0)
        
        export_csv_btn = Button(btn_frame,text="Export CSV",command=self.exportCsv,bg="Blue",fg="black",width=17,font=("times new roman",12,"bold" ))
        export_csv_btn.grid(row=0,column=1)

        update_btn=Button(btn_frame,text="Update",command=self.update_data,width=24,font=("times new roman",12,"bold"),bg="blue",fg="black")
        update_btn.grid(row=0,column=2)
         
        reset_btn=Button(btn_frame,text="Reset",command = self.reset_data,width=24,font=("times new roman",12,"bold"),bg="blue",fg="black")
        reset_btn.grid(row=0,column=3)



        #right label frame
        Right_frame=LabelFrame(main_frame,bd=2,bg="white",fg="black", relief=RIDGE,text="Attendance Details",font=("times new roman",12,"bold"))
        Right_frame.place(x=750,y=10,width=720,height=580)

        table_frame = Frame(Right_frame,bd=2,relief=RIDGE,bg="white")
        table_frame.place(x=5,y=5,width=700,height=455)

        # ======== Scroll Bar Table ======== #
        scroll_x=ttk.Scrollbar(table_frame,orient=HORIZONTAL)
        scroll_y=ttk.Scrollbar(table_frame,orient=VERTICAL) 
        
        self.AttendanceReportTable=ttk.Treeview(table_frame,column=("id","roll","name","department","time","date","attendance"),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)
       
        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)
        scroll_x.config(command=self.AttendanceReportTable.xview)
        scroll_y.config(command=self.AttendanceReportTable.yview)
        self.AttendanceReportTable.heading("id",text="Attendance ID")
        self.AttendanceReportTable.heading("roll",text="Roll")
        self.AttendanceReportTable.heading("name",text="Name") 
        self.AttendanceReportTable.heading("department",text="Department")
        self.AttendanceReportTable.heading("time",text="Time")
        self.AttendanceReportTable.heading("date",text="Date")
        self.AttendanceReportTable.heading("attendance",text="Attendance")
            
        self.AttendanceReportTable["show"]="headings"   
            
        self.AttendanceReportTable.column("id",width=100)
        self.AttendanceReportTable.column("roll",width=100)
        self.AttendanceReportTable.column("name",width=100)
        self.AttendanceReportTable.column("department",width=100)
        self.AttendanceReportTable.column("time",width=100)
        self.AttendanceReportTable.column("date",width=100)
        self.AttendanceReportTable.column("attendance",width=100)
        
        self.AttendanceReportTable.pack(fill=BOTH,expand=1)
        
        self.AttendanceReportTable.bind("<ButtonRelease>",self.getCursor)



#===========Fetch Data From CSV ==========# 
    def fetchData(self,rows):
        self.AttendanceReportTable.delete(*self.AttendanceReportTable.get_children())
        for i in rows:
            self.AttendanceReportTable.insert("",END,values=i)
    
    # import csv
    def importCsv(self):
        global mydata
        mydata.clear()
        fln = filedialog.askopenfilename(initialdir=os.getcwd(),title = "Open CSV",filetypes = (("CSV File","*.csv"),("All File","*.*")),parent=self.root)
        with open(fln) as myfile:
            csvread=csv.reader(myfile,delimiter=",")
            for i in csvread:
                mydata.append(i)
            self.fetchData(mydata)

    #export csv
    def exportCsv(self):
        try:
            if len(mydata)<1:
                messagebox.showerror("No Data","No Data Found to Export",parent=self.root)
                return False
            fln = filedialog.asksaveasfilename(initialdir=os.getcwd(),title = "Open CSV",filetypes = (("CSV File","*.csv"),("All File","*.*")),parent=self.root)
            with open(fln,mode="w",newline="") as myfile:
                exp_write=csv.writer(myfile,delimiter=",")
                for i in mydata:
                    exp_write.writerow(i)
                messagebox.showinfo("Data Export","Your Data Exported to "+os.path.basename(fln)+" Successfully")
        except Exception as es:
            messagebox.showerror("Error",f"Due To :{str(es)}",parent=self.root)

    def getCursor(self,event=""):
        cursor_row=self.AttendanceReportTable.focus()
        content=self.AttendanceReportTable.item(cursor_row)
        rows=content['values']
        self.var_atten_id.set(rows[0])
        self.var_atten_roll.set(rows[1])
        self.var_atten_name.set(rows[2])
        self.var_atten_dep.set(rows[3])
        self.var_atten_time.set(rows[4])
        self.var_atten_date.set(rows[5])
        self.var_atten_attendance.set(rows[6])

    def reset_data(self):
        self.var_atten_id.set("")
        self.var_atten_roll.set("")
        self.var_atten_name.set("")
        self.var_atten_dep.set("")
        self.var_atten_time.set("")
        self.var_atten_date.set("")
        self.var_atten_attendance.set("Status")

    def update_data(self):
        if self.var_atten_attendance.get()=="Status":
            messagebox.showerror("Error","Please Select Attendance Status",parent=self.root)
        else:
            try:
                Update=messagebox.askyesno("Update","Do you want to update this attendance data?",parent=self.root)
                if Update>0:
                    conn=sqlite3.connect("face_recognizer.db")
                    my_cursor=conn.cursor()
                    my_cursor.execute("update attendance set Roll=?,Name=?,Department=?,Time=?,Date=?,Attendance=? where Attendance_id=?",(
                                                                                                                                            self.var_atten_roll.get(),
                                                                                                                                            self.var_atten_name.get(),
                                                                                                                                            self.var_atten_dep.get(),
                                                                                                                                            self.var_atten_time.get(),
                                                                                                                                            self.var_atten_date.get(),
                                                                                                                                            self.var_atten_attendance.get(),
                                                                                                                                            self.var_atten_id.get()
                                                                                                                                        ))
                else:
                    if not Update:
                        return
                messagebox.showinfo("Success","Attendance Successfully Updated",parent=self.root)
                conn.commit()
                conn.close()
            except Exception as es:
                messagebox.showerror("Error",f"Due To :{str(es)}",parent=self.root)



       




if __name__ == "__main__":
    root = Tk()
    obj = Attendance(root)
    root.mainloop()