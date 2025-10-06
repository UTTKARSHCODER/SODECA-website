import random
import smtplib
from email.message import EmailMessage

otp = ""
for i in range(6):
    otp += str(random.randint(0, 9))

server = smtplib.SMTP('smtp.gmail.com', 587)
server.starttls()

from_mail = ""
server.login(from_mail, '')
to_mail = input('Enter Email') #Take email from session

msg = EmailMessage()
msg['Subject'] = "OTP Verification"
msg['From'] = from_mail
msg['To'] = to_mail
msg.set_content("OTP to verify account is: " + otp)

server.send_message(msg)
