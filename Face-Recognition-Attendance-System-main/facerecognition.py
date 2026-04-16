from tkinter import*
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
from time import strftime
from datetime import datetime
import sqlite3
import cv2
import os
import numpy as np

class Face_Recognition:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")

        title_lbl=Label(self.root,text="FACE RECOGNITION",font=("times new roman",35,"bold"),bg="white",fg="green")
        title_lbl.place(x=0,y=0,width=1530,height=45)
        
        
        #first img
        img_top=Image.open(r'img/yoyo.jpeg')
        img_top = img_top.resize((650,700), Image.Resampling.LANCZOS)
        self.photoimg_top=ImageTk.PhotoImage(img_top)

        f_lbl=Label(self.root,image=self.photoimg_top)
        f_lbl.place(x=0,y=55,width=650,height=700)

        #second img
        img_bottom=Image.open(r'img/yoyo1.jpeg')
        img_bottom = img_bottom.resize((950,700), Image.Resampling.LANCZOS)
        self.photoimg_bottom=ImageTk.PhotoImage(img_bottom)

        f_lbl=Label(self.root,image=self.photoimg_bottom)
        f_lbl.place(x=650,y=55,width=950,height=700)

        b1 = Button(f_lbl, text="Face Recognition",command=self.face_recog,font=("times new roman",18,"bold"), bg="red", fg="blue", activebackground="darkred", highlightbackground="darkgreen", relief="raised", bd=3)
        b1.place(x=379,y=640,width=210,height=50)
  #=================ATTENDANCE FUNCTION=================#

    def mark_attendance(self,i,r,n,d):
        with open("attendance.csv","r+",newline="\n") as f:
            myDataList=f.readlines()
            name_list=[]
            for line in myDataList:
                entry=line.split((","))
                name_list.append(entry[0])
            if((i not in name_list) and (r not in name_list) and (n not in name_list) and (d not in name_list)):
                now=datetime.now()
                d1=now.strftime("%d/%m/%Y")
                dtString=now.strftime("%H:%M:%S")
                f.writelines(f"\n{i},{r},{n},{d},{dtString},{d1},Present")




  #================= Face Recognition Function =================#
    def face_recog(self):
        def draw_boundary(img, classifier, scaleFactor, minNeighbors, color, text, clf):
            gray_image = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            features = classifier.detectMultiScale(gray_image, scaleFactor, minNeighbors)

            coord = []

            for (x, y, w, h) in features:
                cv2.rectangle(img, (x, y), (x + w, y + h), (0,255,0), 3)
                id, predict = clf.predict(gray_image[y:y + h, x:x + w])
                confidence = int((100 * (1 - predict / 300)))

                conn=sqlite3.connect("face_recognizer.db")
                my_cursor=conn.cursor()

                # The classifier uses numeric IDs from training data filenames (user.ID.imgnum.jpg)
                # Try direct match first, then try matching by row order
                my_cursor.execute("select Student_id, Name, Roll, Dep from student where Student_id=?", (str(id),))
                result = my_cursor.fetchone()
                
                if not result:
                    # Classifier IDs are from training data filenames, try fetching all students
                    # and match by the numeric training ID
                    my_cursor.execute("select Student_id, Name, Roll, Dep from student")
                    all_students = my_cursor.fetchall()
                    if all_students and id >= 1 and id <= len(all_students):
                        result = all_students[id - 1]  # IDs are 1-based

                conn.close()

                if result:
                    i, n, r, d = str(result[0]), str(result[1]), str(result[2]), str(result[3])
                else:
                    i, n, r, d = "Unknown", "Unknown", "Unknown", "Unknown"

                if confidence > 50:
                    # Draw dark background behind text for readability
                    cv2.rectangle(img, (x, max(0, y - 110)), (x + w, y), (50, 50, 50), -1)
                    cv2.putText(img, f"ID:{i}", (x + 5, max(20, y - 85)), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
                    cv2.putText(img, f"Name:{n}", (x + 5, max(40, y - 65)), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
                    cv2.putText(img, f"Roll:{r}", (x + 5, max(60, y - 45)), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
                    cv2.putText(img, f"Dep:{d}", (x + 5, max(80, y - 25)), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
                    cv2.putText(img, f"Conf:{confidence}%", (x + 5, max(100, y - 5)), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
                    self.mark_attendance(i,r,n,d)
                else:
                    cv2.rectangle(img, (x, y), (x + w, y + h), (0, 0, 255), 3)
                    cv2.rectangle(img, (x, max(0, y - 30)), (x + w, y), (50, 50, 50), -1)
                    cv2.putText(img, f"Unknown ({confidence}%)", (x + 5, max(20, y - 8)), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)     
                coord = [x, y, w, h]
            return coord
        
        def recognize(img, clf, faceCascade):
            coord = draw_boundary(img, faceCascade, 1.1, 10, (255, 25, 255), "Face", clf)
            return img
        
        faceCascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
        clf = cv2.face.LBPHFaceRecognizer_create()
        clf.read("classifier.xml") 
        video_cap = cv2.VideoCapture(0, cv2.CAP_AVFOUNDATION)
        video_cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)
        while True:
            ret, img = video_cap.read()
            img = recognize(img, clf, faceCascade)
            cv2.imshow("Welcome To Face Recognition", img)

            key = cv2.waitKey(10) & 0xFF
            if cv2.waitKey(10) == 27:   # ESC key
                break
        video_cap.release()
        cv2.destroyAllWindows()

              



if __name__ == "__main__":
    root = Tk()
    obj = Face_Recognition(root)
    root.mainloop()