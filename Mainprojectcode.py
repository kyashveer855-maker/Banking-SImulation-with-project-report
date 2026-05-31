from tkinter import Tk,Label,Frame,Entry,Button,messagebox,simpledialog,filedialog
from tkinter.ttk import Combobox
import mygenerator
import DBhandler
import mailhandler
import sqlite3
import time
import shutil
import os
import random
import re

from PIL import Image,ImageTk

def update_time():
    t=time.strftime("📅 %A,%d %b %Y  ⏰%r")
    lbl_datetime.configure(text=t)
    lbl_datetime.after(1000,update_time)


def customer_screen():
    frm=Frame(root)
    frm.configure(bg="white",highlightbackground="black",highlightthickness=2)
    frm.place(relx=0,rely=.18,relwidth=1,relheight=.79)

    def logout_click():
        frm.destroy()
        main_screen()

    def viewdetails_screen():
        ifrm=Frame(frm,highlightbackground="black",highlightthickness=2)
        ifrm.configure(bg="powder blue")
        ifrm.place(relx=.2,rely=.1,relwidth=.6,relheight=.8)

        lbl_ftitle=Label(ifrm,text="View Details Screen",
                font=("arial",20,"bold"),bg="powder blue",fg="black") 
        lbl_ftitle.pack()

        conobj=sqlite3.connect(database="bank.sqlite")
        curobj=conobj.cursor()
        query="select * from users where acn=?"
        curobj.execute(query,(admin_acn,))
        row=curobj.fetchone()
        conobj.close()
        details=f"""
    👤 Name           : {row[1]}

    🏦 ACN             : {row[0]}

    💵 Balance       : {row[7]}
    
    📅 Open Date   : {row[9]}
    """

        lbl_details=Label(ifrm,text=details,
                font=("arial",20,"bold"),bg="powder blue",fg="blue",justify="left",anchor="w") 
        lbl_details.place(x=100,y=100)

    def updatedetails_screen():
        ifrm=Frame(frm,highlightbackground="black",highlightthickness=2)
        ifrm.configure(bg="powder blue")
        ifrm.place(relx=.2,rely=.1,relwidth=.6,relheight=.8)


        def update_details():
            name=etry_name.get()
            pwd=etry_pass.get()
            email=etry_email.get()
            mob=etry_mob.get()

            conobj=sqlite3.connect(database=("bank.sqlite"))
            curobj=conobj.cursor()
            query="update users set name=?,pass=?,email=?,mob=? where acn=?"
            curobj.execute(query,(name,pwd,email,mob,admin_acn))
            conobj.commit()
            conobj.close()

            messagebox.showinfo("Update","Details Updated")
            customer_screen()





        lbl_ftitle=Label(ifrm,text="Update Details Screen",
                font=("arial",20,"bold"),bg="powder blue",fg="black") 
        lbl_ftitle.pack()


        lbl_name=Label(ifrm,text="Name",
                 font=("arial",20,"bold"),bg="powder blue")
        lbl_name.place(relx=.1,rely=.09)
 
        etry_name=Entry(ifrm, font=("arial",16,"bold"),bd=5)
        etry_name.place(relx=.1,rely=.16)


        lbl_email=Label(ifrm,text="Email",
                 font=("arial",20,"bold"),bg="powder blue")
        lbl_email.place(relx=.1,rely=.3)
 
        etry_email=Entry(ifrm, font=("arial",16,"bold"),bd=5)
        etry_email.place(relx=.1,rely=.37)


        lbl_mob=Label(ifrm,text="Mobile no.",
                 font=("arial",20,"bold"),bg="powder blue")
        lbl_mob.place(relx=.6,rely=.3)
 
        etry_mob=Entry(ifrm, font=("arial",16,"bold"),bd=5)
        etry_mob.place(relx=.6,rely=.37)


        lbl_pass=Label(ifrm,text="Password",
                 font=("arial",20,"bold"),bg="powder blue")
        lbl_pass.place(relx=.6,rely=.09)
 
        etry_pass=Entry(ifrm, font=("arial",16,"bold"),bd=5)
        etry_pass.place(relx=.6,rely=.16)

        updatedet_btn=Button(frm,text="Update Details",
                font=("arial",15,"bold"),bg="#0D6EFD",fg="white",bd=5,command=update_details)
        updatedet_btn.place(relx=.62,rely=.57)


        conobj=sqlite3.connect(database="bank.sqlite")
        curobj=conobj.cursor()
        query="select name,pass,email,mob from users where acn=?"
        curobj.execute(query,(admin_acn,))
        tup=curobj.fetchone()
        conobj.close()

        etry_name.insert(0,tup[0])
        etry_pass.insert(0,tup[1])
        etry_email.insert(0,tup[2])
        etry_mob.insert(0,tup[3])






    def deopsit_screen():
        ifrm=Frame(frm,highlightbackground="black",highlightthickness=2)
        ifrm.configure(bg="powder blue")
        ifrm.place(relx=.2,rely=.1,relwidth=.6,relheight=.8)

        lbl_ftitle=Label(ifrm,text="Deposit Screen",
                font=("arial",20,"bold"),bg="powder blue",fg="black") 
        lbl_ftitle.pack()
        
        dep_amnt=simpledialog.askfloat("Deposit Amount","Enter Amount")
        if dep_amnt==None:
            return

        conobj=sqlite3.connect(database=("bank.sqlite"))
        curobj=conobj.cursor()
        query="update users set bal=bal+? where acn=?"
        curobj.execute(query,(dep_amnt,admin_acn))
        conobj.commit()
        conobj.close()
        messagebox.showinfo("Deposit","Amount Deposited ")



    def withdraw_screen():
        ifrm=Frame(frm,highlightbackground="black",highlightthickness=2)
        ifrm.configure(bg="powder blue")
        ifrm.place(relx=.2,rely=.1,relwidth=.6,relheight=.8)

        lbl_ftitle=Label(ifrm,text="Withdraw Screen",
                font=("arial",20,"bold"),bg="powder blue",fg="black") 
        lbl_ftitle.pack()


        widr_amnt=simpledialog.askfloat("Withdraw Amount","Enter Amount to Withdraw")
       
       
        if widr_amnt==None:
            return
        
        conobj=sqlite3.connect(database=("bank.sqlite"))
        curobj=conobj.cursor()
        query="select bal from users where acn=?"
        curobj.execute(query,(admin_acn,))
        bal=curobj.fetchone()[0]
        conobj.close()
       
        if widr_amnt > bal:
            messagebox.showerror("withdraw","Insufficient Balance!!")
            return
        
        conobj=sqlite3.connect(database=("bank.sqlite"))
        curobj=conobj.cursor()
        query="update users set bal=bal-? where acn=?"
        curobj.execute(query,(widr_amnt,admin_acn))
        conobj.commit()
        conobj.close()
        messagebox.showinfo("withdraw","Amount Withdrawn ")


    def transfer_screen():
        ifrm=Frame(frm,highlightbackground="black",highlightthickness=2)
        ifrm.configure(bg="powder blue")
        ifrm.place(relx=.2,rely=.1,relwidth=.6,relheight=.8)

        lbl_ftitle=Label(ifrm,text="Transfer Screen",
                font=("arial",20,"bold"),bg="powder blue",fg="black") 
        lbl_ftitle.pack()

        to_acn=simpledialog.askinteger("Transfer Amount","Enter Account Number")
        
        if to_acn==None:
            return
        
        conobj=sqlite3.connect(database=("bank.sqlite"))
        curobj=conobj.cursor()
        query="select * from users where acn=?"
        curobj.execute(query,(to_acn,))
        row=curobj.fetchone()
        conobj.close()
        if row==None:
            messagebox.showerror("Transfer","Entered Account Number Does Not Exists")
            return
        

        widr_amnt=simpledialog.askfloat("Transfer Amount","Enter Amount to Transfer")
       
       
        if widr_amnt==None:
            return
        
        conobj=sqlite3.connect(database=("bank.sqlite"))
        curobj=conobj.cursor()
        query="select bal from users where acn=?"
        curobj.execute(query,(admin_acn,))
        bal=curobj.fetchone()[0]
        conobj.close()
       
        if widr_amnt > bal:
            messagebox.showerror("Transfer Amoun","Insufficient Balance!!")
            return
        
        conobj=sqlite3.connect(database=("bank.sqlite"))
        curobj=conobj.cursor()
        query1="update users set bal=bal-? where acn=?"
        query2="update users set bal=bal+? where acn=?"
        curobj.execute(query1,(widr_amnt,admin_acn))
        curobj.execute(query2,(widr_amnt,to_acn))
        conobj.commit()
        conobj.close()
        messagebox.showinfo("Transfer Amount",f"{widr_amnt} Amount Transfered to Account no. {to_acn} from Account no. {admin_acn}")




    def dp_up():
        filepath=filedialog.askopenfilename(filetypes=[("image files", "*.jpg *.png *.jpeg")])
        shutil.copy(filepath,f"{admin_acn}.jpg")

        img=Image.open(f"{admin_acn}.jpg").resize((235,170))
        imgtk=ImageTk.PhotoImage(img,master=root)

        dp_lbl=Label(frm,image=imgtk)
        dp_lbl.image=imgtk
        dp_lbl.place(relx=0,rely=.05)

        

    
    
    btn_logout=Button(frm,text="Logout",width=6,
                font=("arial",13,"bold"),fg="white",bg="red",command=logout_click)
    btn_logout.place(relx=.955,rely=0)

    conobj=sqlite3.connect(database=("bank.sqlite"))
    curobj=conobj.cursor()
    query="select name from users where acn=?"
    curobj.execute(query,admin_acn,)
    name= curobj.fetchone()[0]
    conobj.close()
 

    lbl_welcome=Label(frm,text=f"Welcome,{name}",
                font=("times new roman",20,),bg="white") 
    lbl_welcome.place(relx=0,rely=0)

    if os.path.exists(f"{admin_acn}.jpg"):
        filepath=f"{admin_acn}.jpg"
    else:
        filepath="default.jpg"

    imgcu=Image.open(filepath).resize((235,170)) 
    imgctk=ImageTk.PhotoImage(imgcu,master=root)
    dp_lbl=Label(frm,image=imgctk)
    dp_lbl.image=imgctk
    dp_lbl.place(relx=0,rely=.05) 

    updatedp_btn=Button(frm,text="Update Profile ",command=dp_up,
                font=("arial",10,"bold"),bg="grey",fg="white",bd=5)
    updatedp_btn.place(relx=.04,rely=.31)


    viewdet_btn=Button(frm,text="View Details",
                font=("arial",18,"bold"),bg="#0D6EFD",fg="white",bd=5,width=15,command=viewdetails_screen)
    viewdet_btn.place(relx=.0,rely=.37)

    updatedetails_btn=Button(frm,text="Update Details",
                font=("arial",18,"bold"),bg="purple",fg="white",bd=5,width=15,command=updatedetails_screen)
    updatedetails_btn.place(relx=.0,rely=.48)

    deposit_btn=Button(frm,text="Deposit",
                font=("arial",18,"bold"),bg="green",bd=5,fg="white",width=15,command=deopsit_screen)
    deposit_btn.place(relx=.0,rely=.59)

    withdraw_btn=Button(frm,text="Withdraw",
                font=("arial",18,"bold"),bg="blue",bd=5,fg="white",width=15,command=withdraw_screen)
    withdraw_btn.place(relx=.0,rely=.7)

    transfer_btn=Button(frm,text="Transfer",
                font=("arial",18,"bold"),bg="orange",bd=5,fg="white",width=15,command=transfer_screen)
    transfer_btn.place(relx=.0,rely=.81)




def admin_screen():
    frm=Frame(root)
    frm.configure(bg="white",highlightbackground="black",highlightthickness=2)
    frm.place(relx=0,rely=.18,relwidth=1,relheight=.79)

    def logout_click():
        frm.destroy()
        main_screen()

    def openacn_screen():
        ifrm=Frame(frm,highlightbackground="black",highlightthickness=2)
        ifrm.configure(bg="powder blue")
        ifrm.place(relx=.2,rely=.15,relwidth=.6,relheight=.8)

        def create_account():
            name=etry_name.get()
            email=etry_email.get()
            mob=etry_mob.get()
            adhar=etry_adhar.get()
            age=etry_age.get()
            gender=cb_gender.get()

            if len(name)==0:
                messagebox.showerror("Open Account","Name is required")
                return
            
            if len(email)==0:
                messagebox.showerror("Open Account","Email is required")
                return
            
            match=re.fullmatch(r"[a-zA-Z0-9_.$]+@[a0-zA-Z0-9]+\.[a-zA-Z]+" ,email)
            if match==None:
                messagebox.showerror("Open Account","Invalid Email Address")
                return
            
            if len(mob)==0:
                messagebox.showerror("Open Account","Mobile no.  is required")
                return
           
            matchmob=re.fullmatch(r"[6-9]\d{9}",mob)
            if matchmob==None:
                messagebox.showerror("Open Account","Please Enter Valid mobile no.")
                return

            
            if len(adhar)==0:
                messagebox.showerror("Open Account","Adhar  is required")
                return
            
            if len(age)==0:
                messagebox.showerror("Open Account","Age is required")
                return
            
            bal=0
            opendate=time.strftime("%A,%d %b %Y  %r") 
            pwd=mygenerator.generator_password()

            conobj=sqlite3.connect(database=("bank.sqlite"))
            curobj=conobj.cursor()
            query="insert into users values(null,?,?,?,?,?,?,?,?,?)"
            curobj.execute(query,(name,pwd,email,mob,adhar,age,bal,gender,opendate))
            conobj.commit()
            conobj.close()

            
            
            conobj=sqlite3.connect(database=("bank.sqlite"))
            curobj=conobj.cursor()
            query="select max(acn) from users"
            curobj.execute(query,)
            acn_sent= curobj.fetchone()[0]
            conobj.close()

            mailhandler.send_openacn_email(email,name,acn_sent,pwd)
            messagebox.showinfo("create Account","Account opened and credentials are sent to email")
            






        lbl_ftitle=Label(ifrm,text="Open Account Screen",
                font=("arial",20,"bold"),bg="powder blue",fg="Black") 
        lbl_ftitle.pack()

        lbl_name=Label(ifrm,text="Name",
                 font=("arial",20,"bold"),bg="powder blue")
        lbl_name.place(relx=.1,rely=.09)
 
        etry_name=Entry(ifrm, font=("arial",16,"bold"),bd=5)
        etry_name.place(relx=.1,rely=.16)


        lbl_email=Label(ifrm,text="Email",
                 font=("arial",20,"bold"),bg="powder blue")
        lbl_email.place(relx=.1,rely=.3)
 
        etry_email=Entry(ifrm, font=("arial",16,"bold"),bd=5)
        etry_email.place(relx=.1,rely=.37)


        lbl_mob=Label(ifrm,text="Mobile no.",
                 font=("arial",20,"bold"),bg="powder blue")
        lbl_mob.place(relx=.1,rely=.51)
 
        etry_mob=Entry(ifrm, font=("arial",16,"bold"),bd=5)
        etry_mob.place(relx=.1,rely=.58)


        lbl_adhar=Label(ifrm,text="Adhar No.",
                 font=("arial",20,"bold"),bg="powder blue")
        lbl_adhar.place(relx=.6,rely=.09)
 
        etry_adhar=Entry(ifrm, font=("arial",16,"bold"),bd=5)
        etry_adhar.place(relx=.6,rely=.16)


        lbl_age=Label(ifrm,text="Age",
                 font=("arial",20,"bold"),bg="powder blue")
        lbl_age.place(relx=.6,rely=.3)
 
        etry_age=Entry(ifrm, font=("arial",16,"bold"),bd=5)
        etry_age.place(relx=.6,rely=.37)


        lbl_gender=Label(ifrm,text="Gender",
                 font=("arial",20,"bold"),bg="powder blue")
        lbl_gender.place(relx=.6,rely=.51)
 
        cb_gender=Combobox(ifrm,font=("arial",16,"bold"),values=["Male","Female"])
        cb_gender.current(0)
        cb_gender.place(relx=.6,rely=.58)

        submit_btn=Button(ifrm,text="Submit",
                font=("arial",17,"bold"),bg="green",fg="white",bd=5,command=create_account)
        submit_btn.place(relx=.26,rely=.75)


        reset_btn=Button(ifrm,text="Reset",width=6,
                 font=("arial",17,"bold"),bg="red",fg="white",bd=5)
        reset_btn.place(relx=.6,rely=.75)


 


    def viewacn_screen():
        ifrm=Frame(frm,highlightbackground="black",highlightthickness=2)
        ifrm.configure(bg="powder blue")
        ifrm.place(relx=.2,rely=.15,relwidth=.6,relheight=.8)

        def search():
            user_acn=int(etry_acn.get())
            conobj=sqlite3.connect(database=("bank.sqlite"))
            curobj=conobj.cursor()
            query="select name,bal,opendate,email,adhar from users where acn=?"
            curobj.execute(query,(user_acn,))
            row= curobj.fetchone()
            conobj.close()
            if row==None:
                messagebox.showerror("search","Account does not exists")
            else:
                #messagebox.showinfo("search",row)
                details=f"Name = {row[0]}\n\n Bal = {row[1]}\n\n Opendate = {row[2]}\n\n Email = {row[3]}\n\n Adhar = {row[4]}"
                messagebox.showinfo("search",details)


            


        lbl_ftitle=Label(ifrm,text="View Account Screen",
                font=("arial",20,"bold"),bg="powder blue",fg="black") 
        lbl_ftitle.pack()

        lbl_acn=Label(ifrm,text="ACN:",
                 font=("arial",20,"bold"),bg="powder blue")
        lbl_acn.place(relx=.3,rely=.17)
 
        etry_acn=Entry(ifrm, font=("arial",16,"bold"),bd=5)
        etry_acn.place(relx=.4,rely=.17)
        
        search_btn=Button(ifrm,text="🔎Search",width=7,command=search,
                 font=("arial",11),bg="grey",fg="white",bd=5)
        search_btn.place(relx=.7,rely=.17)


        
        


    def closeacn_screen():
        ifrm=Frame(frm,highlightbackground="black",highlightthickness=2)
        ifrm.configure(bg="powder blue")
        ifrm.place(relx=.2,rely=.15,relwidth=.6,relheight=.8)

        def close():
            user_acn=int(etry_acn.get())
             
            conobj=sqlite3.connect(database=("bank.sqlite"))
            curobj=conobj.cursor()
            query="select name,email from users where acn=?"
            curobj.execute(query,(user_acn,))
            row= curobj.fetchone()
            conobj.close()
            if row==None:
                messagebox.showerror("Close Account","Account does not exists")
            else:
                gen_otp=random.randint(1000,9999)
                mailhandler.send_closeacn_email(row[1],row[0],gen_otp)
                user_otp=simpledialog.askinteger("Close Account","Enter OTP")
                if user_otp==gen_otp:
                     conobj=sqlite3.connect(database=("bank.sqlite"))
                     curobj=conobj.cursor()
                     query="delete from users where acn=?"
                     curobj.execute(query,(user_acn,))
                     conobj.commit()
                     conobj.close()
                     messagebox.showinfo("Close Acoount","Account Closed")

                    
                else:
                    messagebox.showerror("Close Acoount","Invalid OTP")
            


        lbl_ftitle=Label(ifrm,text="Close Account Screen",
                font=("arial",20,"bold"),bg="powder blue",fg="black") 
        lbl_ftitle.pack()

        lbl_acn=Label(ifrm,text="ACN:",
                 font=("arial",20,"bold"),bg="powder blue")
        lbl_acn.place(relx=.3,rely=.17)
 
        etry_acn=Entry(ifrm, font=("arial",16,"bold"),bd=5)
        etry_acn.place(relx=.4,rely=.17)

        closeacn_btn=Button(ifrm,text="CLose",width=6,command=close,
                 font=("arial",11),bg="red",fg="white",bd=5)
        closeacn_btn.place(relx=.7,rely=.17)
    
    btn_logout=Button(frm,text="Logout",width=6,
                font=("arial",13,"bold"),fg="white",bg="red",command=logout_click)
    btn_logout.place(relx=.955,rely=0)


    lbl_welcome=Label(frm,text="Welcome Admin 🙏",
                font=("times new roman",20,),bg="white") 
    lbl_welcome.place(relx=0,rely=0)

    btn_openacn=Button(frm,text="Open Account➕",
                font=("arial",17,"bold"),bg="#0D6EFD",fg="white",bd=5,command=openacn_screen)
    btn_openacn.place(relx=.20,rely=.05)

    btn_viewacn=Button(frm,text="View Account",
                font=("arial",17,"bold"),bg="green",fg="white",bd=5,command=viewacn_screen)
    btn_viewacn.place(relx=.44,rely=.05)

    btn_closeacn=Button(frm,text="Close Account",
                font=("arial",17,"bold"),bg="red",bd=5,fg="white",command=closeacn_screen)
    btn_closeacn.place(relx=.67,rely=.05)



def fp_screen():
    frm=Frame(root)
    frm.configure(bg="white",highlightbackground="black",highlightthickness=2)
    frm.place(relx=0,rely=.18,relwidth=1,relheight=.79)

    def back_click():
        frm.destroy()
        main_screen()
    
    def fp_otp():
        user_acn=etry_acn.get()
        user_email=etry_email.get()
        conobj=sqlite3.connect(database=("bank.sqlite"))
        curobj=conobj.cursor()
        query="select name,pass from users where acn=? and email=?"
        curobj.execute(query,(user_acn,user_email))
        tup= curobj.fetchone()
        conobj.close()

        if tup==None:
            messagebox.showerror("Forgot Password","Account does not exists")
            return
        fp_gen_otp=random.randint(1000,9999)
        mailhandler.send_fpotp_email(user_email,tup[0],fp_gen_otp)
        user_otp=simpledialog.askinteger("Forgot Password","Enter OTP")
        if user_otp==None:
            return
        if fp_gen_otp==user_otp:
            messagebox.showinfo("Forgot Password",f"Your Password:{tup[1]} ")



    
    
    btn_back=Button(frm,text="Back",width=6,
                font=("arial",17,"bold"),bg="powder blue",bd=5,command=back_click)
    btn_back.place(relx=0,rely=0)


    lbl_acn=Label(frm,text="User ACN",
                font=("arial",16,"bold"),bg="white")
    lbl_acn.place(relx=.35,rely=.2)

    etry_acn=Entry(frm, font=("arial",16,"bold"),bd=5)
    etry_acn.place(relx=.45,rely=.2)


    lbl_email=Label(frm,text="User Email",
                font=("arial",16,"bold"),bg="white") 
    lbl_email.place(relx=.35,rely=.3)

    etry_email=Entry(frm, font=("arial",16,"bold"),bd=5)
    etry_email.place(relx=.45,rely=.3)


    btn_otp=Button(frm,text="Validate & Send OTP",
                font=("arial",16,"bold"),bg="powder blue",bd=5,command=fp_otp)
    btn_otp.place(relx=.45,rely=.4)






def main_screen():
    frm=Frame(root)
    frm.configure(bg="white",highlightbackground="black",highlightthickness=2)
    frm.place(relx=0,rely=.18,relwidth=1,relheight=.79)

    def fp_click():
        frm.destroy()
        fp_screen()

    def reset():
         etry_acn.delete(0,"end")
         etry_pass.delete(0,"end")
         etry_captcha.delete(0,"end")
         cb_user.current(2)
    
    def login_click():
        global admin_acn
        user_type=cb_user.get()
        admin_acn=etry_acn.get()
        admin_pass=etry_pass.get()
        admin_captcha=etry_captcha.get()


        if user_type=="Admin" and admin_acn=="0" and admin_pass=="Admin" and admin_captcha==captcha.replace(" ",""):
            frm.destroy()
            admin_screen()
        elif user_type=="Customer"and admin_captcha==captcha.replace(" ",""):
            conobj=sqlite3.connect(database=("bank.sqlite"))
            curobj=conobj.cursor()
            query="select * from users where acn=? and pass=?"
            curobj.execute(query,(admin_acn,admin_pass))
            row= curobj.fetchone()
            conobj.close()
            if row==None:
                messagebox.showerror("Login","Invalid ACN/Password")
            else:

                frm.destroy()
                customer_screen()
            
        else:
            messagebox.showerror("User Type","Invalid Credentials")


    lbl_user=Label(frm,text="User Type🙍🏻",
                font=("arial",16,"bold"),bg="white")
    lbl_user.place(relx=.35,rely=.1)


    cb_user=Combobox(frm,values=["Customer","Admin",'----Select----']
                     ,font=("arial",16,"bold"))
    cb_user.current(2)
    cb_user.config(state="readonly")

    cb_user.place(relx=.45,rely=.1)

    lbl_acn=Label(frm,text="User ACN💳",
                font=("arial",16,"bold"),bg="white")
    lbl_acn.place(relx=.35,rely=.2)

    etry_acn=Entry(frm, font=("arial",16,"bold"),bd=5)
    etry_acn.place(relx=.45,rely=.2)

    lbl_pass=Label(frm,text="Password🔑",
                font=("arial",16,"bold"),bg="white")
    lbl_pass.place(relx=.35,rely=.3) 

    etry_pass=Entry(frm, font=("arial",16,"bold"),bd=5,show="*")
    etry_pass.place(relx=.45,rely=.3)

    captcha=mygenerator.generator_captcha()
    
    lbl_show_cap=Label(frm,text=captcha,
                font=("serif",16,"bold"),bg="grey",fg="black",width=9)
    lbl_show_cap.place(relx=.48,rely=.4)

    def refresh_captcha():
        nonlocal captcha
        captcha = mygenerator.generator_captcha()
        lbl_show_cap.configure(text=captcha)
        

  
   
    btn_caprefresh=Button(frm,text="Refresh",
                font=("arial",9,"bold"),bg="white",bd=5,command=refresh_captcha)
    btn_caprefresh.place(relx=.57,rely=.4)


    lbl_captcha=Label(frm,text="User Captcha",
                font=("arial",16,"bold"),bg="white")
    lbl_captcha.place(relx=.35,rely=.5)

    etry_captcha=Entry(frm, font=("arial",16,"bold"),bd=5)
    etry_captcha.place(relx=.45,rely=.5)

    btn_login=Button(frm,text="Login",
                font=("arial",17,"bold"),fg="white",bg="#0D6EFD",bd=5,command=login_click)
    btn_login.place(relx=.46,rely=.6)

    btn_reset=Button(frm,text="Reset",
                font=("arial",17,"bold"),fg="white",bg="red",bd=5,command=reset)
    btn_reset.place(relx=.54,rely=.6)

    btn_fp=Button(frm,text="Forget password",width=17,
                font=("arial",12,"bold"),fg="white",bg="#0D6EFD",bd=5,command=fp_click)
    btn_fp.place(relx=.47,rely=.7)

    

root=Tk()
root.state("zoomed")
root.configure(bg="#0D6EFD")
root.resizable(width=False,height=False)

lbl_title=Label(root,text="Banking simulation",
                font=("Stencil",50,"bold",'underline'),bg="#0D6EFD",fg="white")
lbl_title.pack()

lbl_datetime=Label(root,text=time.strftime("📅 %A,%d %b %Y  ⏰%r"),
                   font=("arial",15),bg='#0D6EFD',fg="red")

lbl_datetime.pack(pady=20)
update_time()

img=Image.open("banklogoblue.png").resize((300,150))
imgTk=ImageTk.PhotoImage(img,master=root)

lbl_logo1=Label(root,image=imgTk)
lbl_logo1.place(relx=0,rely=0)
lbl_logo2=Label(root,image=imgTk)
lbl_logo2.place(relx=.8,rely=0)


lbl_footer=Label(root,text="Developed by :@ kyashveer855@gmail.com",
                font=("arial",13,),bg='#0D6EFD')
lbl_footer.pack(side="bottom")

main_screen()

root.mainloop()

 