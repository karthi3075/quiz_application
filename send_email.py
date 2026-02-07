from email.message import EmailMessage
import ssl
import smtplib
import random
import os
from dotenv import load_dotenv
from datetime import datetime, timedelta, timezone
ist_offset = timezone(timedelta(hours=5, minutes=30))
def send_otp(receiver_email,subject,otp): 
    load_dotenv()
    email_sender=os.getenv("email_sender")
    email_password=os.getenv("email_password")
    #any failure place email sender and email password directly in this place
    email_receiver=receiver_email
    subject=subject
    if otp==123:
        now=datetime.now(ist_offset)
        login_time=now.strftime("%d/%m/%Y %I:%M:%S %p")
        body="Your account is logined at :"+login_time
    else:
        body="Your one time password is:"+str(otp)

    em=EmailMessage()
    em["From"]=email_sender
    em["To"]=email_receiver
    em["Subject"]=subject
    em.set_content(body)

    context=ssl.create_default_context()
    with smtplib.SMTP_SSL("smtp.gmail.com",465,context=context) as smtp:
        smtp.login(email_sender,email_password)
        smtp.sendmail(email_sender,email_receiver,em.as_string())