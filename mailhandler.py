import gmail
import random
app_pwd="" #your email id
mailid="" #your email App Password

def send_openacn_email(to,name,acn,pwd):
    con=gmail.GMail(mailid,app_pwd)
    text=f"""Greetings💐
Dear {name},
Welcome to Banking Simulation By Yashveer.

We are pleased to inform you that your account has been successfully created. Your account details are provided below:

Account Number: {acn}
Temporary Password: {pwd}

For security reasons, we recommend that you log in and change your password as soon as possible.

Important Security Information:

Keep your account credentials confidential.
Do not share your password with anyone.
If you did not request this account, please contact our support team immediately.

You can access your account using the following link:

Website: https://www.YashBanksimulation.in

Thank you for choosing [Company/Bank Name].

Best regards,

Banking Simulation By Yashveer
Customer Support Team
Email: kyashveer855@gmail.com
Website: https://www.YashBanksimulation.in
"""
    msg=gmail.Message(to=to,text=text,subject="Account Opened")
    con.send(msg)


def send_closeacn_email(to,name,otp):
    con=gmail.GMail(mailid,app_pwd)
    text=f""""Dear {name},
We have received a request to close your account associated with this email address.

To verify your identity and proceed with the account closure request, please use the One-Time Password (OTP) provided below:

OTP: {otp}

This OTP is valid for 10 minutes and can only be used once.

Important:

Do not share this OTP with anyone.
Our team will never ask for your OTP via phone, email, or message.
If you did not request account closure, please ignore this email or contact our support team immediately.

Once verified, your account closure request will be processed according to our policies.

Thank you for your cooperation.

Best regards,
Banking Simulation By Yashveer
kyashveer855@gmail.com
https://www.YashBanksimulation.in
"""
    msg=gmail.Message(to=to,text=text,subject="Account Closing")
    con.send(msg)



def send_fpotp_email(to,name,otp):
    con=gmail.GMail(mailid,app_pwd)
    text=f""""Dear {name},
We have received a request to recover your Account Password associated with this email address.

To verify your identity and proceed with the account closure request, please use the One-Time Password (OTP) provided below:

OTP: {otp}

This OTP is valid for 10 minutes and can only be used once.

Important:

Do not share this OTP with anyone.
Our team will never ask for your OTP via phone, email, or message.
If you did not request account closure, please ignore this email or contact our support team immediately.

Once verified, your account closure request will be processed according to our policies.

Thank you for your cooperation.

Best regards,
Banking Simulation By Yashveer
kyashveer855@gmail.com
https://www.YashBanksimulation.in
"""
    msg=gmail.Message(to=to,text=text,subject="Password Recover OTP")
    con.send(msg)

